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
