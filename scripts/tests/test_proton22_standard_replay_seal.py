import copy, hashlib, importlib.util, json, pathlib, subprocess, sys, tempfile, unittest, zipfile
HERE=pathlib.Path(__file__).resolve().parent.parent/"ci"
spec=importlib.util.spec_from_file_location("seal",HERE/"proton22-standard-replay-seal.py")
s=importlib.util.module_from_spec(spec);spec.loader.exec_module(s)

def valid_pins():
    p=json.loads((HERE/"proton22-standard-replay-pins.json").read_text())
    p["smoke_job"]=123456
    for n,k in enumerate(s.NAMES,1):
        p[k].update(id=10+n,size=100,sha256="a"*64)
    p["archive"].update(inner_sha512="b"*128,inner_bytes=5)
    return p

def fixture():
    p=valid_pins()
    run={"id":s.RUN,"run_attempt":1,"status":"completed","conclusion":"success","head_sha":s.HEAD,
        "head_branch":s.BRANCH,"event":"pull_request","path":".github/workflows/smoke.yml","repository":{"id":s.REPO},"head_repository":{"id":s.REPO},
        "pull_requests":[{"number":22,"head":{"sha":s.HEAD,"repo":{"id":s.REPO}},"base":{"sha":s.BASE,"repo":{"id":s.REPO}}}]}
    merge={"sha":s.MERGE,"tree":{"sha":s.TREE},"parents":[{"sha":s.BASE},{"sha":s.HEAD}]}
    jobs={"jobs":[]}
    for jid,name,steps in (
        (s.VERSION_JOB,"Version",("Checkout","Version","Record the Wine gitlink tested by this assembly")),
        (s.BUILD_JOB,"Build / Build "+s.BUILD,("Checkout","Establish verified protected Docker and ordinary socket gate","Patch","Configure","Make "+s.BUILD,
         "Confirm protected Smoke container quiescence","Upload protected Smoke gate evidence","Verify protected Smoke redist checksum",
         "Upload artifact "+s.BUILD+".tar.gz","Upload artifact "+s.BUILD+".sha512sum")),
        (p["smoke_job"],"Smoke / Smoke "+s.BUILD,("Download assembled Proton","Extract and locate proton","Boot prefix and run trivial PE",
         "Assert sentinel and prefix","Upload smoke diagnostics"))):
        jobs["jobs"].append(dict(id=jid,name=name,head_sha=s.HEAD,status="completed",conclusion="success",run_id=s.RUN,run_attempt=1,
            steps=[dict(name=x,conclusion="success") for x in steps]))
    a={k:dict(id=p[k]["id"],name=name,size_in_bytes=p[k]["size"],digest="sha256:"+p[k]["sha256"],expired=False,
        workflow_run=dict(id=s.RUN,head_sha=s.HEAD,head_branch=s.BRANCH,repository_id=s.REPO,head_repository_id=s.REPO)) for k,name in s.NAMES.items()}
    return p,run,jobs,merge,a

def route_fixture(work,token):
    product=work/"product"
    def pe(bits,tag):
        b=bytearray(256);b[:2]=b'MZ';b[0x3c:0x40]=(0x80).to_bytes(4,"little")
        b[0x80:0x84]=b'PE\0\0';b[0x84:0x86]=(0x14c if bits==32 else 0x8664).to_bytes(2,"little")
        b[0x98:0x9a]=(0x10b if bits==32 else 0x20b).to_bytes(2,"little");b[-1]=tag
        return bytes(b)
    def put(path, data):
        path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(data)
    f=product/"files"
    base_sources={
        "vrclient/bin/vrclient.dll":f/"lib/wine/i386-windows/vrclient.dll",
        "vrclient/bin/vrclient_x64.dll":f/"lib/wine/x86_64-windows/vrclient_x64.dll",
        "windows/syswow64/d3d8.dll":f/"share/default_pfx/drive_c/windows/syswow64/d3d8.dll"}
    dxvk_sources=dict(base_sources,**{
        "windows/syswow64/d3d8.dll":f/"lib/wine/dxvk/i386-windows/d3d8.dll",
        "windows/system32/d3d8.dll":f/"lib/wine/dxvk/x86_64-windows/d3d8.dll"})
    for tag,src in enumerate(dict.fromkeys([*base_sources.values(),*dxvk_sources.values()]),1):
        bits=64 if "x86_64-windows" in str(src) or "system32" in str(src) else 32
        put(src,pe(bits,tag))
    for lane in s.LANES:
        root=work/lane;root.mkdir()
        bits=lane[-2:];lines=[];prefix=root/"compat/pfx"
        for phase in ("run","direct") if lane.startswith("default") else ("run",):
            mark=token+"_"+(lane if phase=="run" else "direct"+bits)
            witness=f"PROTON18_PE_BITS={bits} TOKEN={mark}"
            file="proton18-probe.txt" if phase=="run" else "proton18-direct.txt"
            put(prefix/"drive_c"/file,(witness+"\n").encode())
            put(root/(phase+"-stdout.log"),(witness+"\r\n").encode() if phase=="direct" else b"")
            lines += [f"PROTON_PE{bits}_EXIT phase={phase} 0","STDOUT_SENTINEL "+("present" if phase=="direct" else "absent"),
                f"PREFIX_PROC_PRE_WAIT phase={phase} rc=1 live=1 unknown=0 preexisting_opaque=4",
                f"PREFIX_SERVER_CLEANUP phase={phase} mode=natural wait=0 kill=not_needed",f"PREFIX_PROC_POST_WAIT phase={phase} rc=0 live=0 unknown=0 preexisting_opaque=4",
                f"FILE_SENTINEL PASS phase={phase} PROTON18_PE_BITS={bits} TOKEN={mark}"]
        lines += ["PREFIX_REGISTRY system.reg file","PREFIX_REGISTRY user.reg file","PREFIX_ASSET_COPY_MATCH_NOT_GRAPHICS_RUNTIME",f"PROTON_PE{bits}_FRESH_PREFIX PASS"]
        (root/"receipt.txt").write_text("\n".join(lines)+"\n")
        for name in ("system.reg","user.reg"):
            put(prefix/name,b"WINE REGISTRY Version 2\n")
        mode="dxvk" if lane=="dxvk64" else "default"
        paths={"vrclient/bin/vrclient.dll":32,"vrclient/bin/vrclient_x64.dll":64,"windows/syswow64/d3d8.dll":32}
        if mode=="dxvk":paths["windows/system32/d3d8.dll"]=64
        (root/"prefix-assets.json").write_text(json.dumps(dict(status="PREFIX_ASSET_COPY_MATCH_NOT_GRAPHICS_RUNTIME",mode=mode,
            rows=[{"path":p,"abi":b,"sha256":hashlib.sha256((dxvk_sources if mode=="dxvk" else base_sources)[p].read_bytes()).hexdigest()} for p,b in paths.items()])))
        for p in paths:
            put(prefix/"drive_c"/p,(dxvk_sources if mode=="dxvk" else base_sources)[p].read_bytes())
    return product

class SealTests(unittest.TestCase):
    def test_pins(self):
        p=valid_pins();s.validate(p)
        for kind in s.NAMES:
            for field in ("id","size","sha256"):
                q=copy.deepcopy(p);q[kind][field]=None
                with self.assertRaises(ValueError):s.validate(q)
        for k,field in (("run_id",51988043498),("head_sha","a"*40),("smoke_job",None)):
            with self.assertRaises(ValueError):s.validate(dict(p,**{k:field}))
        q=copy.deepcopy(p);q["archive"]["id"]=q["checksum"]["id"]
        with self.assertRaises(ValueError):s.validate(q)
    def test_measured_inner_length_requires_exact_outer_and_independent_hash(self):
        # Exact archive is too large for the connector; hosted replay
        # authenticates outer ZIP first and independently checks SHA-512.
        p=valid_pins();p["archive"]["inner_bytes"]="MEASURE_AFTER_OUTER_SHA256"
        s.validate(p)
        for wrong in (None,0,-1,True,"measure",8*1024**3+1):
            q=copy.deepcopy(p);q["archive"]["inner_bytes"]=wrong
            with self.assertRaises(ValueError):s.validate(q)
        for field in ("sha256","inner_sha512","id","size"):
            q=copy.deepcopy(p);q["archive"][field]=None
            with self.assertRaises(ValueError):s.validate(q)
        with tempfile.TemporaryDirectory() as d:
            root=pathlib.Path(d);bundle=root/"archive.zip";data=b"actual test archive content"
            with zipfile.ZipFile(bundle,"w") as z:z.writestr(s.NAMES["archive"],data)
            q=p["archive"].copy();q.update(size=bundle.stat().st_size,sha256=s.v.hash_file(bundle,"sha256"),inner_sha512=hashlib.sha512(data).hexdigest())
            output=root/"out"
            path,size=s.seal_inner_archive(bundle,q,output);self.assertEqual((path.read_bytes(),size),(data,len(data)))
            for i,delta in enumerate((
               {"inner_sha512":"a"*128},{"sha256":"a"*64},{"size":q["size"]+1},{"inner_bytes":len(data)-1})):
                with self.assertRaises(ValueError):s.seal_inner_archive(bundle,q|delta,root/f"wrong{i}")
    def test_metadata(self):
        f=fixture();s.metadata(*f)
        for i,key,value in ((1,"conclusion","failure"),(1,"run_attempt",2),(1,"head_sha","a"*40),(1,"id",51983033252),(3,"parents",[]),(3,"tree",{"sha":"b"*40})):
            q=copy.deepcopy(f);q[i][key]=value
            with self.assertRaises(ValueError):s.metadata(*q)
        for kind in s.NAMES:
            for field,value in (("expired",True),("digest","sha256:"+"b"*64),("id",0),("name","older-artifact")):
                q=copy.deepcopy(f);q[4][kind][field]=value
                with self.assertRaises(ValueError):s.metadata(*q)
        for i in range(3):
            q=copy.deepcopy(f);q[2]["jobs"][i]["steps"][0]["conclusion"]="skipped"
            with self.assertRaises(ValueError):s.metadata(*q)
    def test_zip(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/"receipt.zip"
            def make(items):
                with zipfile.ZipFile(p,"w") as z:
                    for n,b in items:z.writestr(n,b)
                return dict(size=p.stat().st_size,sha256=s.v.hash_file(p,"sha256"))
            pin=make([("token",b"exact\n")]);self.assertEqual(s.small(p,pin,{"token"})["token"],b"exact\n")
            pin=make([("token",b"exact\n"),("../token",b"forged")])
            with self.assertRaises(ValueError):s.small(p,pin,{"token"})
    def test_routes(self):
        token="P18_123_1"
        for old,new in (("",""),("EXIT phase=direct 0","EXIT phase=direct 124"),("TOKEN=P18_123_1_direct64","TOKEN=OLD"),
                       ("STDOUT_SENTINEL present","STDOUT_SENTINEL absent"),("mode=natural wait=0 kill=not_needed","kill=1 wait=0"),
                       ("live=0 unknown=0","live=1 unknown=0"),("PREFIX_REGISTRY user.reg file","PREFIX_REGISTRY user.reg absent")):
            with tempfile.TemporaryDirectory() as d:
                w=pathlib.Path(d);product=route_fixture(w,token)
                if old:
                    p=w/"default64/receipt.txt";p.write_text(p.read_text().replace(old,new))
                    with self.assertRaises(ValueError):s.classify(w,token,product)
                else:self.assertEqual(s.classify(w,token,product)["routes_passed"],7)
        with tempfile.TemporaryDirectory() as d:
            w=pathlib.Path(d);product=route_fixture(w,token)
            p=w/"dxvk64/prefix-assets.json";r=json.loads(p.read_text());r["rows"].pop();p.write_text(json.dumps(r))
            with self.assertRaises(ValueError):s.classify(w,token,product)
    def test_natural_wait_avoids_kill_exit_race(self):
        token="P18_123_1"
        with tempfile.TemporaryDirectory() as d:
            w=pathlib.Path(d);product=route_fixture(w,token)
            result=s.classify(w,token,product)
            self.assertEqual(result["routes_passed"],7)
            self.assertTrue(all(x["cleanup"]["classification"]=="NATURALLY_QUIESCENT" for x in result["routes"]))
            p=w/"default64/receipt.txt"
            r=p.read_text();pre="PREFIX_PROC_PRE_WAIT phase=direct rc=1 live=1 unknown=0 preexisting_opaque=4"
            valid=r.replace(pre,pre.replace("rc=1 live=1","rc=0 live=0"));p.write_text(valid)
            result=s.classify(w,token,product)
            self.assertEqual(next(x for x in result["routes"] if x["lane"]=="default64" and x["phase"]=="direct")["cleanup"]["classification"],"ALREADY_QUIESCENT")
            for old,new in (
                ("mode=natural wait=0 kill=not_needed","kill=1 wait=0"),
                ("mode=natural wait=0 kill=not_needed","mode=natural wait=124 kill=not_needed"),
                ("mode=natural wait=0 kill=not_needed","mode=natural wait=1 kill=not_needed"),
                ("PREFIX_PROC_PRE_WAIT phase=direct rc=0 live=0 unknown=0","PREFIX_PROC_PRE_WAIT phase=direct rc=1 live=0 unknown=1"),
                ("PREFIX_PROC_POST_WAIT phase=direct rc=0 live=0","PREFIX_PROC_POST_WAIT phase=direct rc=1 live=1"),
                ("PREFIX_PROC_PRE_WAIT phase=direct","PREFIX_PROC_PRE_WAIT phase=run"),
                ("PREFIX_PROC_POST_WAIT phase=direct","PREFIX_PROC_POST_WAIT phase=run"),
                ("mode=natural wait=0 kill=not_needed","mode=natural wait=0 kill=not_needed\nFORCED_RECOVERY_FAIL phase=direct kill=0 wait=0 rc=0")):
                self.assertIn(old,valid);p.write_text(valid.replace(old,new))
                with self.assertRaises(ValueError):s.classify(w,token,product)
    def test_snapshot_helper_import_closure(self):
        with tempfile.TemporaryDirectory() as d:
            path=pathlib.Path(d)/"process-identities.json"
            subprocess.run([sys.executable,"-B",str(HERE/"proton18-replay-unpack.py"),"--snapshot-proc",str(path)],check=True)
            rows=json.loads(path.read_text())
            self.assertTrue(rows)
            self.assertTrue(all(len(row)==2 and all(isinstance(i,str) and i.isdecimal() for i in row) for row in rows))
    def test_actual_route_receipts_fail_closed(self):
        token="P18_123_1"
        for mutation in ("missing_witness","wrong_witness","symlink_witness","stale_asset_hash","changed_copy","missing_registry","stdout_mismatch"):
            with self.subTest(mutation=mutation), tempfile.TemporaryDirectory() as d:
                w=pathlib.Path(d);product=route_fixture(w,token)
                p=w/"default64/compat/pfx"
                marker=p/"drive_c/proton18-direct.txt"
                if mutation=="missing_witness":marker.unlink()
                elif mutation=="wrong_witness":marker.write_text("wrong")
                elif mutation=="symlink_witness":
                    old=marker.read_bytes();marker.unlink();q=p/"drive_c/elsewhere.txt";q.write_bytes(old);marker.symlink_to(q)
                elif mutation=="stale_asset_hash":
                    q=w/"dxvk64/prefix-assets.json";r=json.loads(q.read_text());r["rows"][0]["sha256"]="f"*64;q.write_text(json.dumps(r))
                elif mutation=="changed_copy":
                    q=p/"drive_c/vrclient/bin/vrclient.dll";b=q.read_bytes();q.write_bytes(b[:-1]+bytes([b[-1]^1]))
                elif mutation=="missing_registry":(p/"user.reg").unlink()
                elif mutation=="stdout_mismatch":(w/"default64/direct-stdout.log").write_bytes(b"wrong\n")
                with self.assertRaises(ValueError):s.classify(w,token,product)
if __name__=="__main__":unittest.main()
