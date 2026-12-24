import importlib.util,json,os,pathlib,subprocess,sys,tarfile,tempfile
spec=importlib.util.spec_from_file_location("pack",pathlib.Path(__file__).resolve().parent.parent/"ci"/"proton18-preprefix-archive.py")
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
with tempfile.TemporaryDirectory() as d:
    d=pathlib.Path(d)
    root=d/'files';root.mkdir()
    for sub in ('bin','lib/wine','share/wine','share/default_pfx/drive_c/users','share/default_pfx_arm64','share/unexpected','lib/.ssh'):
        (root/sub).mkdir(parents=True)
    for name in ['wine','wineserver']:
        p=root/'bin'/name;p.write_bytes(b'\x7fELFsynthetic');p.chmod(0o755)
    (root/'lib/wine/real.so').write_bytes(b'synthetic binary')
    (root/'lib/wine/alias.so').symlink_to('real.so')
    (root/'share/wine/public.inf').write_text('public runtime')
    for sub in ('share/default_pfx/user.reg','share/default_pfx/drive_c/users/private','share/default_pfx_arm64/system.reg','share/unexpected/data','lib/.ssh/private','lib/token.json','share/wine/private.pem','share/wine/user.reg'):
        (root/sub).write_text('SYNTHETIC_PRIVATE_MARKER')
    out=d/'good'
    mod.pack(root,out,{'head':'fixture','run_id':1})
    manifest=json.loads((out/'provenance.json').read_text())
    tar=out/manifest['archive']
    assert mod.sha256(tar)==manifest['archive_sha256']
    assert manifest['status']=='UNVERIFIED_PRE_PREFIX_RUNTIME_ONLY'
    with tarfile.open(tar) as t:
        names=t.getnames()
        assert 'files/bin/wine' in names and 'files/lib/wine/alias.so' in names
        assert t.getmember('files/lib/wine/alias.so').issym()
        assert t.getmember('files/lib/wine/alias.so').linkname=='real.so'
        for item in t:
            if item.isfile():
                assert b'SYNTHETIC_PRIVATE_MARKER' not in t.extractfile(item).read()
    for name,target in [('escape.so','../../../../outside'),('absolute.so','/etc/passwd'),('excluded.so','../../share/default_pfx/user.reg'),('outside-return.so','../../../files/lib/wine/real.so')]:
        p=root/'lib/wine'/name;p.symlink_to(target)
        try:mod.pack(root,d/name,{})
        except (ValueError,RuntimeError):pass
        else:raise RuntimeError('unsafe link accepted')
        p.unlink()
    fifo=root/'lib/wine'/'fifo';os.mkfifo(fifo)
    try:mod.pack(root,d/'fifo',{})
    except ValueError:pass
    else:raise RuntimeError('FIFO accepted')
    fifo.unlink()
    # Missing executable itself is valid diagnostic evidence, not proof of boot.
    (root/'bin/wineserver').unlink()
    mod.pack(root,d/'missing',{})
    m=json.loads((d/'missing/provenance.json').read_text())
    assert m['executables']['wineserver']['state']=='absent-or-not-file'
    # Caller provenance cannot be forged by merely supplying paths.
    p=subprocess.run([sys.executable,str(pathlib.Path(mod.__file__)),str(d),str(d/'fake'),str(d/'evidence')],capture_output=True)
    assert p.returncode!=0 and not (d/'fake').exists()
print('8 pre-prefix artifact controls passed, including 5 unsafe-member refusals and a missing-executable observation')
