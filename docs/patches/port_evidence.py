"""Static Wine port provenance and signed-edit comparison; not equivalence."""
import hashlib
from pathlib import PurePosixPath as P
import re

ROOT = P("patches")
CLAIM = re.compile(r"^Description: Ported from GE-Proton ((?:patches/)?[^\s]+?\.patch|(?:patches/)?[^\s]+?/)(?:\.(?:\s|$)|$)")
HUNK = re.compile(rb"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@(?: |$)")
HEX = re.compile(r"[0-9a-f]{40}")
HEX256 = re.compile(r"[0-9a-f]{64}")


def digest_events(events):
    h = hashlib.sha256()
    for event in events:
        for item in event:
            h.update(len(item).to_bytes(8, "big")); h.update(item)
    return h.hexdigest()


def patch_events(raw):
    """Parse complete textual hunks; reject ambiguous/binary or malformed input.

    Compare raw old/new path headers and ordered signed lines, without hunk
    coordinates or context. Context-lines have a separate digest. No bodies
    are stored in the evidence fixture. Preserve CR bytes and no-newline marks.
    """
    lines = raw.split(b"\n")
    if raw.endswith(b"\n"): lines.pop()
    signed, contextual = [], []
    old = new = None
    remain_old = remain_new = 0
    hunks = 0
    last_sign = None
    in_patch_tail = False
    for i, line in enumerate(lines):
        if remain_old or remain_new:
            if line == b"\\ No newline at end of file":
                if last_sign is None: return None
                event = (old, new, line)
                contextual.append(event)
                if last_sign in (b"+", b"-"): signed.append(event)
                continue
            # Older rebased patches omit the leading space on a blank
            # context line. Treat it as context only within declared hunk
            # counts; never count it as an added/deleted line.
            if line == b"": line = b" "
            sign = line[:1]
            if sign not in (b" ", b"+", b"-"): return None
            remain_old -= sign != b"+"
            remain_new -= sign != b"-"
            if remain_old < 0 or remain_new < 0: return None
            event = (old, new, line)
            contextual.append(event)
            if sign != b" ": signed.append(event)
            last_sign = sign
            continue
        if line == b"\\ No newline at end of file" and last_sign is not None:
            event = (old, new, line)
            contextual.append(event)
            if last_sign in (b"+", b"-"): signed.append(event)
            last_sign = None
            continue
        last_sign = None
        if line.startswith(b"diff --git "):
            old = new = None
            in_patch_tail = False
        elif line.startswith(b"--- "):
            old = line[4:]
            new = None
            in_patch_tail = False
        elif line.startswith(b"+++ "):
            new = line[4:]
        elif line.startswith((b"GIT binary patch", b"Binary files ")):
            return None
        elif line.startswith(b"@@ "):
            m = HUNK.match(line)
            if not m or old is None or new is None: return None
            remain_old, remain_new = int(m[2] or b"1"), int(m[4] or b"1")
            hunks += 1
            in_patch_tail = True
        elif line == b"--" and i + 2 == len(lines) and re.fullmatch(rb"\d+(?:\.\d+)+(?:[.-][a-zA-Z0-9.]+)?", lines[i+1]):
            break  # older format-patch footer with stripped trailing space
        elif in_patch_tail and line[:1] in (b"+", b"-", b" ") and line != b"-- ":
            return None  # excess body outside declared hunk
        elif line == b"-- ":
            in_patch_tail = False  # mail footer
    if remain_old or remain_new or not hunks or not signed: return None
    return hunks, signed, contextual


def signatures(raws):
    """Keep ordering across direct child patches; no filename-only equality."""
    h, signed, context = 0, [], []
    for raw in raws:
        result = patch_events(raw)
        if result is None: return None
        count, edits, body = result
        h += count; signed.extend(edits); context.extend(body)
    if not h: return None
    return dict(hunks=h, edits=len(signed), signed_sha256=digest_events(signed),
                context_sha256=digest_events(context))


def source_claim(body):
    claims = [(i, CLAIM.match(line)) for i, line in enumerate(body.splitlines(), 1)]
    claims = [(i, m[1]) for i, m in claims if m]
    if len(claims) != 1: return None
    line, raw = claims[0]
    scope = "directory" if raw.endswith("/") else "file"
    raw = raw.rstrip("/")
    if not raw.startswith("patches/"): raw = "patches/" + raw
    path = P(raw)
    if str(path) != raw or ROOT not in path.parents or ".." in path.parts or path.is_absolute(): return None
    if scope == "file" and path.suffix != ".patch": return None
    return dict(source=str(path), provenance_scope=scope, definition_line=line)


def build_port_evidence(wine_blobs, order, read_blob):
    result = {}
    for path, blob in sorted(wine_blobs.items()):
        if path.name != "definition" or path.parent.parent != ROOT: continue
        claim = source_claim(read_blob(path).decode("utf-8", "replace"))
        if not claim: continue
        targets = [p for p in sorted(wine_blobs) if p.parent == path.parent and p.suffix == ".patch"]
        raws = [read_blob(p) for p in targets]
        result[str(path)] = dict(**claim, definition_blob=blob,
            series_line=order.get(path.parent.name), targets=[dict(path=str(p), blob=wine_blobs[p], signature=signatures([raw])) for p,raw in zip(targets,raws)],
            combined_signature=signatures(raws))
    return result


def valid_signature(s):
    if s is None: return True
    return (isinstance(s, dict) and set(s)=={"hunks","edits","signed_sha256","context_sha256"}
        and type(s["hunks"]) is int and s["hunks"] > 0 and type(s["edits"]) is int and s["edits"]>0
        and all(isinstance(s[k],str) and HEX256.fullmatch(s[k]) for k in ("signed_sha256","context_sha256")))


def validate_ports(evidence, inventory):
    defs = evidence.get("port_definitions")
    if not isinstance(defs,dict): raise ValueError("Wine evidence has no port definitions; refresh using --wine-repo")
    by_path = {r["path"]:(blob, r["series_line"]) for blob,rows in inventory.items() for r in rows}
    def require(ok):
        if not ok: raise ValueError("Wine evidence has invalid port definitions or target inventory; refresh using --wine-repo")
    for path,row in defs.items():
        d=P(path); src=P(row["source"]); scope=row["provenance_scope"]; line=row["series_line"]
        require(str(d)==path and d.name=="definition" and d.parent.parent==ROOT and ".." not in d.parts)
        require(str(src)==row["source"] and ROOT in src.parents and ".." not in src.parts and scope in ("file","directory") and (scope!="file" or src.suffix==".patch"))
        require(isinstance(row["definition_blob"],str) and HEX.fullmatch(row["definition_blob"]) and type(row["definition_line"]) is int and row["definition_line"]>0)
        require(line is None or type(line) is int and line>0)
        targets=row["targets"]
        require(isinstance(targets,list) and valid_signature(row["combined_signature"]))
        expected=sorted(p for p in by_path if P(p).parent==d.parent)
        require([r["path"] for r in targets]==expected)
        for t in targets:
            require(by_path[t["path"]]==(t["blob"],line) and valid_signature(t["signature"]))
    return defs


def canonical_signature(s):
    return None if s is None else {k:s[k] for k in ("hunks","edits","signed_sha256","context_sha256")}


def routes_for(path, raw, defs):
    routes = []
    source = signatures([raw])
    for definition, row in sorted(defs.items()):
        scope=row["provenance_scope"]
        if (scope=="file" and str(path)!=row["source"]) or (scope=="directory" and str(path.parent)!=row["source"]): continue
        if scope=="file":
            targets=row["targets"]; dest=row["combined_signature"]; match="explicit_file_provenance"
        else:
            targets=[t for t in row["targets"] if P(t["path"]).name==path.name]
            if len(targets)==1: dest=targets[0]["signature"]; match="same_basename_candidate"
            else: targets=[]; dest=None; match="directory_only"
        dest = canonical_signature(dest)
        status="not_comparable" if source is None or dest is None else ("identical_signed_edits" if source["signed_sha256"]==dest["signed_sha256"] else "different_signed_edits")
        routes.append(dict(definition=definition,definition_blob=row["definition_blob"],definition_line=row["definition_line"],
            provenance_scope=scope,source_claim=row["source"],series_line=row["series_line"],target_match=match,
            targets=[dict(path=t["path"],blob=t["blob"]) for t in targets],
            comparison=dict(status=status,source=source,destination=dest),equivalence="unverified"))
    return routes
