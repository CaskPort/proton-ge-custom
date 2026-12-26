import os, pathlib, subprocess, tempfile
script=pathlib.Path(__file__).resolve().parents[1]/"ci"/"proton18-container-quiesce.sh"
for case, expected in [('absent',True),('stop',True),('remove',True),('foreign',False),('query-error',False),('final-query-error',False),('stuck',False)]:
    with tempfile.TemporaryDirectory() as directory:
        d=pathlib.Path(directory); state=d/'state'; state.write_text('absent' if case=='absent' else 'running')
        fake=d/'docker'
        fake.write_text("""#!/bin/bash
set -eu
case "$1" in
ps)
  [[ "$CASE" != query-error ]] || exit 2
  if [[ "$CASE" == final-query-error && "$(cat "$STATE")" == absent ]]; then exit 2; fi
  if [[ "$(cat "$STATE")" != absent ]]; then echo 123456789abc; fi
  ;;
inspect)
  if [[ "$CASE" == foreign ]]; then echo foreign; else echo proton18-diag-123-1; fi
  ;;
stop)
  if [[ "$CASE" == stop || "$CASE" == final-query-error ]]; then echo absent > "$STATE"; fi
  ;;
rm)
  if [[ "$CASE" == remove ]]; then echo absent > "$STATE"; fi
  ;;
*) exit 2 ;;
esac
""")
        fake.chmod(0o755)
        env=dict(os.environ, PATH=str(d)+":"+os.environ["PATH"], CASE=case,STATE=str(state))
        result=subprocess.run(['bash',str(script),'proton18-diag-123-1'],env=env,capture_output=True,text=True)
        assert (result.returncode==0)==expected,(case,result)
        assert ('PROTON18_CONTAINER_QUIESCENT' in result.stdout)==expected,(case,result)
        if case=='foreign':assert state.read_text()=='running'
print('7 local synthetic container quiescence controls passed; no real Docker claim')

# Exercise the shipped configure.sh parser, generated Makefile, and its actual
# test-container Docker recipe (Docker transport is a synthetic recorder).
import json, shutil
root=script.parents[2]
workflow=(root/".github/workflows/_job_build.yml").read_text()
transport=next(line.strip() for line in workflow.splitlines()
               if line.strip().startswith("args+=(--docker-opts"))
with tempfile.TemporaryDirectory() as directory:
    d=pathlib.Path(directory)
    src=d/"src"; src.mkdir()
    for filename in ("configure.sh","Makefile.in"):
        shutil.copyfile(root/filename,src/filename)
    (src/"configure.sh").chmod(0o755)
    work=d/"build"; work.mkdir()
    home=d/"home";home.mkdir()
    fake=d/"docker"; logfile=d/"docker.jsonl"
    fake.write_text("""#!/usr/bin/env python3
import json, os, sys
with open(os.environ["DOCKER_LOG"],"a") as log:
    log.write(json.dumps(sys.argv[1:])+chr(10))
if "stat" in sys.argv:
    print(os.getuid())
""")
    fake.chmod(0o755)
    env=dict(os.environ, PATH=str(d)+":"+os.environ["PATH"],
             HOME=str(home), DOCKER_LOG=str(logfile))
    env.pop("CCACHE_DIR",None);env.pop("CARGO_HOME",None)
    # The old CI invocation reproduces the exact parse failure before Docker.
    old='name=proton18-diag-123-1; args=(--docker-opts="--name=$name --label=io.caskport.proton18.run=$name"); ../src/configure.sh --container-engine=docker "${args[@]}"'
    bad=subprocess.run(["bash","-c",old],cwd=work,env=env,capture_output=True,text=True)
    assert bad.returncode!=0 and "Unrecognized option --docker-opts=--name=" in bad.stderr,bad
    assert not logfile.exists()
    # Extract the actual workflow argument expression, not a parallel copy.
    command='name=proton18-diag-123-1; args=(); '+transport+'; ../src/configure.sh --container-engine=docker "${args[@]}"'
    good=subprocess.run(["bash","-c",command],cwd=work,env=env,capture_output=True,text=True)
    assert good.returncode==0,good
    generated=(work/"Makefile").read_text()
    assert "DOCKER_OPTS :=  --name=proton18-diag-123-1 --label=io.caskport.proton18.run=proton18-diag-123-1" in generated,generated
    run=subprocess.run(["make","test-container"],cwd=work,env=env,capture_output=True,text=True)
    assert run.returncode==0,run
    args=json.loads(logfile.read_text().splitlines()[-1])
    assert args.count("--name=proton18-diag-123-1")==1,args
    assert args.count("--label=io.caskport.proton18.run=proton18-diag-123-1")==1,args
    assert "-e" in args and "CCACHE_DIR="+str(home/".ccache") in args,args
print("configure old syntax red; new exact workflow parser/generated Makefile/Docker argv control green")
