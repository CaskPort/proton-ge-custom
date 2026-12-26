import copy,hashlib,importlib.util,pathlib,tempfile,zipfile
ci=pathlib.Path(__file__).resolve().parents[1]/"ci"
spec=importlib.util.spec_from_file_location("seal",ci/"proton18-clean-redist-seal.py");s=importlib.util.module_from_spec(spec);spec.loader.exec_module(s)
def reject(fn):
    try:fn()
    except ValueError:return
    raise AssertionError("accepted bad source/security pin")
meta=dict(run_id=s.RUN,run_attempt=1,head_sha=s.PRODUCT,product_tree=s.PRODUCT_TREE,
          workflow_head_sha=s.WORKFLOW,workflow_tree=s.WORKFLOW_TREE,wine_commit=s.WINE,
          wine_tree=s.WINE_TREE,conclusion="success")
for i,kind in enumerate(s.KINDS,1):meta[kind]=dict(id=i,size=100,sha256="a"*64)
meta["archive"]["inner_sha512"]="b"*128
s.validate(meta)
for key,value in (("head_sha",s.WORKFLOW),("workflow_head_sha",s.PRODUCT),("conclusion",None),("run_attempt",2)):
    reject(lambda:s.validate(dict(meta,**{key:value})))
bad=copy.deepcopy(meta);bad["archive"]["id"]=None;reject(lambda:s.validate(bad))
bad=copy.deepcopy(meta);bad["checksum"]["id"]=bad["archive"]["id"];reject(lambda:s.validate(bad))
source={"BUILD_NAME":s.BUILD,"PRODUCT_COMMIT":s.PRODUCT,"PRODUCT_TREE":s.PRODUCT_TREE,
        "WINE_COMMIT":s.WINE,"WINE_TREE":s.WINE_TREE,"GITHUB_SHA":s.WORKFLOW,
        "GITHUB_RUN_ID":str(s.RUN),"GITHUB_RUN_ATTEMPT":"1"}
s.verify_source_seal(source)
reject(lambda:s.verify_source_seal(dict(source,PRODUCT_COMMIT=s.WORKFLOW)))
reject(lambda:s.verify_source_seal(dict(source,GITHUB_SHA=s.PRODUCT)))
engine="DOCKER_SERVER_BEFORE 29.4.2\nDOCKER_SERVER_AFTER 29.10.2\nDOCKER_CLIENT_AFTER 29.10.2\nDOCKER_ENGINE_DEFAULT_SECURITY apparmor=yes seccomp=builtin\n"
gate=["CONTAINER_APPARMOR docker-default enforce"]
for bits,routes in ((64,("libc","direct")),(32,("libc","direct","socketcall"))):
    for route in routes:
        for family,kind in (("unix","plain"),("unix","cloexec"),("alg","plain")):
            gate.append(f"SOCKET_SECURITY_GATE bits={bits} route={route} family={family} type={kind} errno={0 if family=='unix' else 1} result=pass")
gate.append("SECURE_BUILD_GATE PASS");g="\n".join(gate)+"\n"
prep="prep_exit=0; tee_exit=0; explicit_terminal_markers=0\nomitted_distinct_markers=0\ncopied_wineopenxr_loader_check_exit=0\n"
assert s.verify_security(engine,g,prep)["sdk_gate_rows"]==15
reject(lambda:s.verify_security(engine.replace("seccomp=builtin","seccomp=unconfined"),g,prep))
reject(lambda:s.verify_security(engine,g.replace("family=alg type=plain errno=1","family=alg type=plain errno=0",1),prep))
reject(lambda:s.verify_security(engine,g.replace(gate[2],gate[1],1),prep))
reject(lambda:s.verify_security(engine,g,prep.replace("markers=0","markers=1",1)))
with tempfile.TemporaryDirectory() as d:
    z=pathlib.Path(d)/"evidence.zip"
    with zipfile.ZipFile(z,"w") as bundle:
        for name,data in (("proton18-secure-engine.txt",engine),("proton18-secure-gate.txt",g),("proton18-prep-summary.txt",prep)):
            bundle.writestr(name,data)
    meta["build_evidence"].update(size=z.stat().st_size,sha256=hashlib.sha256(z.read_bytes()).hexdigest())
    assert s.evidence(z,meta)["sdk_gate_rows"]==15
    with zipfile.ZipFile(z,"a") as bundle:bundle.writestr("extra.txt","unexpected")
    reject(lambda:s.evidence(z,meta))
    meta["build_evidence"].update(size=z.stat().st_size,sha256=hashlib.sha256(z.read_bytes()).hexdigest())
    reject(lambda:s.evidence(z,meta))
print("16 synthetic source-seal/security controls: distinct product/workflow IDs, null pins, protected both ABIs and AF_ALG deny, strict prep and bounded exact ZIP")
