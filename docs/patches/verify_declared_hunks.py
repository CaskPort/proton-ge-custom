#!/usr/bin/env python3
"""Secondary, read-only evidence for strictly uncomparable textual hunks."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile

from port_evidence import HUNK, digest_events

P = "5fb10f6e657045ca5b59b74c395860d6f1b9098f"
W = "970db1881e1d5924d58f68cccac453587b149c75"
SAFE_PATH = re.compile(rb"[a-zA-Z0-9._/+\-]+")
SHA = re.compile(r"[0-9a-f]{40}")


DIFF = re.compile(rb"diff --git a/([^ ]+) b/([^ ]+)")
VERSION = re.compile(rb"\d+(?:\.\d+)+(?:[.-][a-zA-Z0-9.]+)?")

def require(ok, message):
    if not ok: raise ValueError(message)

def safe(path):
    return SAFE_PATH.fullmatch(path) and all(q not in (b"", b".", b"..") for q in path.split(b"/"))

def counts_and_signature(raw):
    """Only accept literal surplus context after exhausted declared counts."""
    lines = raw.split(b"\n")
    if lines[-1] == b"": lines.pop()
    stats, edits, overflow = {}, [], []
    path = old = new = last = None
    adding = deleting = False
    left = right = hunks = file_hunks = 0
    tail = False
    marker = b"\\ No newline at end of file"
    for i,line in enumerate(lines,1):
        if left or right:
            if line == marker:
                require(last is not None, "unattached marker")
                if last != b" ": edits.append((old,new,line))
                last = None
                continue
            line = line or b" "
            sign = line[:1]
            require(sign in (b" ",b"+",b"-"),"invalid hunk")
            left -= sign != b"+"; right -= sign != b"-"
            require(min(left,right)>=0,"exceeds hunk counts")
            if sign != b" ":
                edits.append((old,new,line))
                stats[path][int(sign==b"-")] += 1
            last=sign
            continue
        if line == marker:
            require(last is not None,"unattached marker")
            if last != b" ": edits.append((old,new,line))
            last=None
            continue
        last=None
        if line.startswith(b"diff --git "):
            require(path is None or file_hunks>0,"missing textual hunk")
            m=DIFF.fullmatch(line)
            require(m and m[1]==m[2] and safe(m[1]),"ambiguous/special path")
            path=m[1]
            require(path not in stats,"duplicate file")
            stats[path]=[0,0]
            old=new=None
            adding=deleting=tail=False
            file_hunks=0
        elif path is None:
            continue
        elif line in (b"-- ",b"--") and tail:
            require(i<len(lines) and VERSION.fullmatch(lines[i]) and all(not t for t in lines[i+1:]),"ambiguous footer")
            break
        elif line.startswith(b"--- ") and not tail and old is None:
            old=line[4:]
            require(old==b"a/"+path or old==b"/dev/null" and adding,"old path mismatch")
        elif line.startswith(b"+++ ") and not tail and old is not None and new is None:
            new=line[4:]
            require(new==b"b/"+path or new==b"/dev/null" and deleting,"new path mismatch")
            require(adding==(old==b"/dev/null") and deleting==(new==b"/dev/null"),"file mode/path mismatch")
        elif line.startswith(b"@@ "):
            m=HUNK.match(line)
            require(m and old is not None and new is not None,"invalid hunk header")
            left,right=int(m[2] or b"1"),int(m[4] or b"1")
            require(left or right,"empty hunk")
            hunks+=1;file_hunks+=1;tail=True
        elif tail:
            require(line.startswith(b" "),"non-context surplus or unknown text")
            overflow.append(i)
        elif re.fullmatch(rb"index [0-9a-f]+\.\.[0-9a-f]+(?: 100(?:644|755))?",line):
            require(old is None,"late index metadata")
        elif line in (b"new file mode 100644",b"new file mode 100755"):
            require(old is None and not adding and not deleting,"invalid mode")
            adding=True
        elif line in (b"deleted file mode 100644",b"deleted file mode 100755"):
            require(old is None and not adding and not deleting,"invalid mode")
            deleting=True
        else:
            raise ValueError("unsupported metadata")
    require(not left and not right and hunks and file_hunks and edits,"incomplete or no textual edits")
    return {"hunks":hunks,"signed":digest_events(edits),"signed_records":len(edits),
            "counts":{k.decode("ascii"):v for k,v in sorted(stats.items())},"excess_context_lines":overflow}


def git_stat(raw):
    with tempfile.TemporaryDirectory() as d:
        r = subprocess.run(["git", "apply", "--numstat", "-z", "-"], cwd=d, input=raw,
                           capture_output=True, timeout=15, check=True)
    if r.stderr or not r.stdout.endswith(b"\0"):
        raise ValueError("Git numstat warning or malformed output")
    result = {}
    for row in r.stdout[:-1].split(b"\0"):
        fields = row.split(b"\t")
        if len(fields) != 3:
            raise ValueError("unsupported numstat record")
        a, b, path = fields
        if not a.isdigit() or not b.isdigit() or not safe(path):
            raise ValueError("binary or ambiguous numstat record")
        key = path.decode("ascii")
        if key in result: raise ValueError("duplicate numstat path")
        result[key] = [int(a), int(b)]
    return result


def checked(raw):
    out = counts_and_signature(raw)
    if out["counts"] != git_stat(raw):
        raise ValueError("declared counts disagree with default Git numstat")
    return out


def blob(repo, rev, path, sha):
    if not isinstance(sha, str) or not SHA.fullmatch(sha) or not isinstance(path,str) or not path.startswith("patches/") or not safe(path.encode("ascii")):
        raise ValueError("invalid source identity")
    cmd = ["git", "-C", str(repo)]
    resolved = subprocess.check_output(cmd+["rev-parse", f"{rev}:{path}"]).decode().strip()
    raw = subprocess.check_output(cmd+["cat-file","blob",sha])
    actual = hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
    if resolved != sha or actual != sha: raise ValueError("pinned blob mismatch")
    return raw


def scan(proton, wine, catalog):
    if catalog["baseline"] != P or catalog["wine_pin"] != W:
        raise ValueError("catalog pin changed; review the scope")
    pin = subprocess.check_output(["git","-C",str(proton),"rev-parse",f"{P}:wine"]).decode().strip()
    if pin != W: raise ValueError("Wine gitlink mismatch")
    results=[]
    for row in catalog["patches"]:
        for r in row.get("wine_port_routes") or []:
            if r["comparison"]["status"] != "not_comparable": continue
            if len(r["targets"]) != 1 or r["series_line"] is None or r["equivalence"] != "unverified":
                raise ValueError("unsupported secondary route")
            t=r["targets"][0]
            left=checked(blob(proton,P,row["source"],row["blob"]))
            right=checked(blob(wine,W,t["path"],t["blob"]))
            if left["excess_context_lines"] or not right["excess_context_lines"]:
                raise ValueError("expected only target context overflow")
            results.append({"source":row["source"],"source_blob":row["blob"],"target":t["path"],"target_blob":t["blob"],
                            "strict_status":"not_comparable","secondary_status":"same_declared_signed_edits" if left["signed"]==right["signed"] else "different_declared_signed_edits",
                            "source_receipt":left,"target_receipt":right,"equivalence":"unverified"})
    if len(results)!=8 or len({x["source"] for x in results})!=8:
        raise ValueError("expected eight distinct strict unknown routes")
    summary=dict(Counter(x["secondary_status"] for x in results))
    if summary!={"same_declared_signed_edits":3,"different_declared_signed_edits":5}:
        raise ValueError("secondary outcome changed; review required")
    return {"proton_baseline":P,"wine_pin":W,"results":results,"summary":summary}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--proton-repo",type=Path,required=True)
    p.add_argument("--wine-repo",type=Path,required=True)
    p.add_argument("--catalog",type=Path,required=True)
    p.add_argument("--check",type=Path)
    a=p.parse_args()
    raw=a.catalog.read_bytes()
    if hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()!="972f6de210825ebd47f2e115ec04f285a7e9fc4d":
        raise SystemExit("catalog blob changed; review secondary scope")
    actual=scan(a.proton_repo,a.wine_repo,json.loads(raw))
    version=subprocess.check_output(["git","--version"],text=True).strip()
    if a.check:
        saved=json.loads(a.check.read_text())
        if not isinstance(saved["git_version"],str) or not saved["git_version"].startswith("git version "): raise SystemExit("invalid recorded Git version")
        if saved["evidence"] != actual: raise SystemExit("secondary evidence changed")
        print("recorded:",saved["git_version"],"observed:",version,json.dumps(actual["summary"],sort_keys=True),"MATCH")
    else:
        print(json.dumps({"git_version":version,"evidence":actual},ensure_ascii=False,indent=2))
if __name__=="__main__":main()
