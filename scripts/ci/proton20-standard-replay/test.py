import hashlib, importlib.util, io, os, pathlib, subprocess, sys, tempfile, unittest
root = pathlib.Path(__file__).parent
def load(name,path):
    spec = importlib.util.spec_from_file_location(name,path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result
collector=load('collector',root/'collect.py')
redactor_path=pathlib.Path(sys.argv.pop(1))
redactor=load('redactor',redactor_path)
class Test(unittest.TestCase):
    def test_bounds_drains_and_hashes(self):
        raw=b'x'*(3*collector.MAX_LINE)+b'\n'+b'\n'.join(f'foo.c:{i}: error: bad'.encode() for i in range(1,72))+b'\nmake: *** Error 2\n'
        data=collector.collect(io.BytesIO(raw),redactor)
        self.assertEqual(data['bytes'],len(raw))
        self.assertEqual(data['sha256'],hashlib.sha256(raw).hexdigest())
        self.assertEqual(data['oversize_lines'],1)
        self.assertEqual(data['recognized'],72)
        self.assertEqual(len(data['first']),20)
        self.assertEqual(len(data['final']),18)
        self.assertEqual(data['indicators']['make_error'],1)
    def test_redacts(self):
        raw=b'foo.c:1: error: https://hidden.example/path\nfoo.c:2: error: password: foo\nfoo.c:3: error: ghp_abcdefghijklmnopqrstuvwxyz\n'
        value=str(collector.collect(io.BytesIO(raw),redactor))
        for secret in ('hidden.example','password','ghp_abc'):
            self.assertNotIn(secret,value)
    def test_empty(self):
        data=collector.collect(io.BytesIO(),redactor)
        self.assertEqual(data['recognized'],0)
        self.assertEqual(data['logical_lines'],0)
    def test_make_exit_survives_pipeline(self):
        with tempfile.TemporaryDirectory() as tmp:
            receipt=pathlib.Path(tmp)/'receipt.json'
            script='''set +e
            (printf 'make: *** test Error 2\\n'; exit 2) | "$1" -B "$2" "$3" "$4"
            statuses=("${PIPESTATUS[@]}")
            (( statuses[1] == 0 )) || exit 99
            exit "${statuses[0]}"
            '''
            p=subprocess.run(['bash','-c',script,'bash',sys.executable,str(root/'collect.py'),str(redactor_path),str(receipt)])
            self.assertEqual(p.returncode,2)
            self.assertTrue(receipt.exists())
unittest.main()
