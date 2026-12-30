#!/usr/bin/env python3
"""Execute literal preparation stage slices with disposable repositories and bounded stubs."""
import os, pathlib, re, shutil, subprocess as sp, sys, tempfile, unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
import hashlib
BASE='d5e7d578390142c97edefa1f45050c4b244e875b'
GIT=shutil.which('git')
if not GIT:raise RuntimeError('git required')
if __name__=='__main__' and len(sys.argv)==3 and all(not a.startswith('-') for a in sys.argv[1:]):
    old_path,new_path=map(pathlib.Path,sys.argv[1:]);sys.argv[1:]=[]
    old_bytes=old_path.read_bytes();NEW=new_path.read_text()
elif (ROOT/'old/protonprep.sh').is_file() and (ROOT/'new/protonprep.sh').is_file():
    old_bytes=(ROOT/'old/protonprep.sh').read_bytes();NEW=(ROOT/'new/protonprep.sh').read_text()
else:
    old_bytes=sp.check_output([GIT,'-C',str(ROOT),'show',BASE+':patches/protonprep-valve-staging.sh'],timeout=15)
    NEW=(ROOT/'patches/protonprep-valve-staging.sh').read_text()
OLD=old_bytes.decode()
if hashlib.sha1(b'blob '+str(len(old_bytes)).encode()+b'\0'+old_bytes).hexdigest()!='73b765a6a79528247d6d74d0cd8a4855e209bc39':raise RuntimeError('wrong baseline blob')

def git(path,*args):
    return sp.check_output([GIT,'-C',str(path),*args],text=True).strip()

def pre(src):
    return src[:src.index('# patch functions')]

def section(src,kind):
    lines=src.splitlines()
    if kind=='entry':
        idx=next(i for i,l in enumerate(lines) if l.strip() in ('pushd dxvk','enter_pinned_submodule dxvk'))
        return '\n'.join(lines[idx:idx+3])+'\n'
    if kind=='subtree':
        idx=next(i for i,l in enumerate(lines) if l.strip() in ('pushd wineopenxr','enter_tracked_subtree wineopenxr'))
        return '\n'.join(lines[idx:idx+3])+'\n'
    if kind=='legacy':
        a=src.index('if [ \"${1:-}\" = \"--check\" ]; then');b=src.index('### (1) PREP SECTION ###',a)
        return src[a:b]
    if kind=='copy':
        idx=next(i for i,l in enumerate(lines) if l.strip().startswith('echo "WINE: -WINEOPENXR- copy'))
        return '\n'.join(lines[idx:idx+3])+'\n'
    if kind=='staging':
        a=next(i for i,l in enumerate(lines) if 'patchinstall.py DESTDIR=' in l);b=next(i for i in range(a,len(lines)) if lines[i].strip().endswith('-W Staging'))
        return '\n'.join(lines[a:b+1])+'\n'
    if kind=='revert': return next(l for l in lines if 'git revert --no-commit e813ca' in l)+'\n'
    if kind=='generate':
        i=next(i for i,l in enumerate(lines) if l.strip()=='echo "WINE: RUN AUTOCONF TOOLS/MAKE_REQUESTS"')
        return '\n'.join(lines[i+1:i+3])+'\n'
    raise ValueError(kind)

class Prep(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.d=pathlib.Path(self.temp.name);self.root=self.d/'repo';self.root.mkdir();self.bin=self.d/'bin';self.bin.mkdir();self.calls=self.d/'calls';self.calls.write_text('')
        git(self.root,'init','-q');git(self.root,'-c','user.name=test','-c','user.email=test@example.invalid','commit','-qm','root','--allow-empty')
        (self.root/'patches').mkdir();(self.root/'wine').mkdir();(self.root/'wine/dlls').mkdir()
        self.child=self.root/'dxvk';self.child.mkdir();git(self.child,'init','-q');git(self.child,'-c','user.name=test','-c','user.email=test@example.invalid','commit','-qm','child','--allow-empty');sha=git(self.child,'rev-parse','HEAD');git(self.root,'update-index','--add','--cacheinfo','160000,'+sha+',dxvk');git(self.root,'-c','user.name=test','-c','user.email=test@example.invalid','commit','-qm','pin');
        # Stub every destructive git call before delegating only read-only queries.
        self.write(self.bin/'git',f'''#!/bin/bash
case "$1" in
 reset|clean|revert|checkout) echo "$1:$PWD" >> "$CALLS"; [[ "$FAULT" != "$1" ]];;
 rev-parse|ls-tree) exec {GIT} "$@";;
 -C)
   if [[ "$3" == rev-parse ]]; then exec {GIT} "$@"; fi
   if [[ "$2" == wine && "$3" == archive ]]; then
      echo archive >> "$CALLS"; {GIT} "$@" || exit $?; [[ "$FAULT" != archive ]]; exit $?
   fi
   if [[ "$2" == "$FIXTURE_ROOT"/.wine-check-* && ( "$3" == init || "$3" == -c ) ]]; then
      echo shadow-setup >> "$CALLS"; exec {GIT} "$@"
   fi
   exit 99;;
 *) echo unexpected-git >&2; exit 98;;
esac
''')
        self.write(self.bin/'mktemp','#!/bin/bash\n[[ "$FAULT" != mktemp ]] || exit 74\nexec /usr/bin/mktemp "$@"\n')
        self.write(self.bin/'autoreconf','#!/bin/bash\necho autoreconf >> "$CALLS"\n[[ "$FAULT" != autoreconf ]]\n')
        self.write(self.root/'wine/tools/make_requests','#!/bin/bash\necho make-requests >> "$CALLS"\n[[ "$FAULT" != make-requests ]]\n')
        self.write(self.root/'wine-staging/staging/patchinstall.py','#!/bin/bash\necho staging >> "$CALLS"\n[[ "$FAULT" != staging ]]\n')
    def write(self,p,s):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s);p.chmod(0o700)
    def run_slice(self,src,kind,fault='',initial=None):
        self.calls.write_text('');script=self.root/'patches/probe.sh';start='' if kind in ('entry','subtree','legacy') else 'cd wine\n';script.write_text(pre(src)+start+section(src,kind)+'\nprintf "CONFIGURE_REACHED\\n"\n')
        env=os.environ|{'PATH':str(self.bin)+':/usr/bin:/bin','CALLS':str(self.calls),'FAULT':fault,'FIXTURE_ROOT':str(self.root)}
        r=sp.run(['bash',str(script)]+(['--check'] if kind=='legacy' else []),cwd=initial or self.root,env=env,text=True,capture_output=True,timeout=8)
        return r,self.calls.read_text().splitlines()
    def red(self,kind,fault='',initial=None):
        r,c=self.run_slice(OLD,kind,fault,initial);self.assertEqual(r.returncode,0,(r.stdout,r.stderr));self.assertIn('CONFIGURE_REACHED',r.stdout);return c
    def blocked(self,kind,stage,fault='',initial=None):
        r,c=self.run_slice(NEW,kind,fault,initial);self.assertEqual(r.returncode,43,(r.stdout,r.stderr));self.assertNotIn('CONFIGURE_REACHED',r.stdout);self.assertIn('FAILED stage='+stage,r.stderr);return c
    def test_missing_child(self):
        shutil.rmtree(self.child);old=self.red('entry');self.assertEqual(old,['reset:'+str(self.root),'clean:'+str(self.root)]);self.assertEqual(self.blocked('entry','submodule-path:dxvk'),[])
    def test_plain_directory(self):
        shutil.rmtree(self.child);self.child.mkdir();self.assertEqual(self.red('entry'),['reset:'+str(self.child),'clean:'+str(self.child)]);self.assertEqual(self.blocked('entry','submodule-identity:dxvk'),[])
    def test_wrong_commit(self):
        git(self.child,'-c','user.name=test','-c','user.email=test@example.invalid','commit','-qm','wrong','--allow-empty');self.assertEqual(len(self.red('entry')),2);self.assertEqual(self.blocked('entry','submodule-identity:dxvk'),[])
    def test_symlink(self):
        other=self.d/'other';self.child.rename(other);self.child.symlink_to(other,target_is_directory=True);self.assertEqual(len(self.red('entry')),2);self.assertEqual(self.blocked('entry','submodule-path:dxvk'),[])
    def test_wrong_root(self):
        self.assertEqual(self.blocked('entry','repo-root',initial=self.d),[])
    def test_valid(self):
        r,c=self.run_slice(NEW,'entry');self.assertEqual(r.returncode,0,r.stderr);self.assertEqual(c,['reset:'+str(self.child),'clean:'+str(self.child)]);self.assertIn('CONFIGURE_REACHED',r.stdout)
    def test_reset_and_clean_failure(self):
        for fail,n in [('reset',1),('clean',2)]:
            with self.subTest(fail=fail):self.assertEqual(len(self.red('entry',fail)),2);self.assertEqual(len(self.blocked('entry','submodule-'+fail,fail)),n)
    def test_tracked_subtree_and_foreign_checkout(self):
        tree=self.root/'wineopenxr';tree.mkdir();(tree/'owned.txt').write_text('tracked');git(self.root,'add','wineopenxr');git(self.root,'-c','user.name=test','-c','user.email=test@example.invalid','commit','-qm','tracked subtree');r,c=self.run_slice(NEW,'subtree');self.assertEqual(r.returncode,0,r.stderr);self.assertEqual(c,['checkout:'+str(tree),'clean:'+str(tree)]);git(tree,'init','-q');git(tree,'-c','user.name=test','-c','user.email=test@example.invalid','commit','-qm','foreign','--allow-empty');self.assertEqual(len(self.red('subtree')),2);self.assertEqual(self.blocked('subtree','subtree-root:wineopenxr'),[])
    def test_copy_missing_and_valid(self):
        self.red('copy');self.blocked('copy','wineopenxr-copy');(self.root/'wineopenxr').mkdir();(self.root/'wineopenxr/source.txt').write_text('fixture');r,_=self.run_slice(NEW,'copy');self.assertEqual(r.returncode,0,r.stderr);self.assertEqual((self.root/'wine/dlls/wineopenxr/source.txt').read_text(),'fixture')
    def test_staging_failure(self):
        self.assertEqual(self.red('staging','staging'),['staging']);self.assertEqual(self.blocked('staging','staging','staging'),['staging']);r,c=self.run_slice(NEW,'staging');self.assertEqual(r.returncode,0);self.assertEqual(c,['staging'])
    def test_revert_failure(self):
        self.assertEqual(len(self.red('revert','revert')),1);self.assertEqual(len(self.blocked('revert','configure-revert','revert')),1)
    def test_generation_failures(self):
        self.assertEqual(self.red('generate','autoreconf'),['autoreconf','make-requests']);self.assertEqual(self.blocked('generate','autoreconf','autoreconf'),['autoreconf']);self.assertEqual(self.red('generate','make-requests'),['autoreconf','make-requests']);self.assertEqual(self.blocked('generate','make-requests','make-requests'),['autoreconf','make-requests']);r,c=self.run_slice(NEW,'generate');self.assertEqual(r.returncode,0);self.assertEqual(c,['autoreconf','make-requests'])
    def pin_legacy_children(self):
        for name in ('wine','wine-staging'):
            d=self.root/name
            git(d,'init','-q');(d/'fixture.txt').write_text(name);git(d,'add','fixture.txt');git(d,'-c','user.name=test','-c','user.email=test@example.invalid','commit','-qm','source')
            git(self.root,'update-index','--add','--cacheinfo','160000,'+git(d,'rev-parse','HEAD')+','+name)
        git(self.root,'-c','user.name=test','-c','user.email=test@example.invalid','commit','-qm','pin legacy children')
    def assert_shadow_removed(self):self.assertEqual(list(self.root.glob('.wine-check-*')),[])
    def test_legacy_shadow_allocation_and_partial_export(self):
        self.pin_legacy_children();self.assertEqual(self.blocked('legacy','check-shadow-allocation','mktemp'),[]);self.assert_shadow_removed()
        old=self.red('legacy','archive');self.assertEqual(old,['archive','shadow-setup','shadow-setup','shadow-setup']);self.assert_shadow_removed()
        self.assertEqual(self.blocked('legacy','check-shadow-export','archive'),['archive']);self.assert_shadow_removed()
    def test_legacy_shadow_exact_pin_and_success(self):
        self.pin_legacy_children();r,c=self.run_slice(NEW,'legacy');self.assertEqual(r.returncode,0,(r.stdout,r.stderr));self.assertEqual(c,['archive','shadow-setup','shadow-setup','shadow-setup']);self.assert_shadow_removed()
        git(self.root/'wine','-c','user.name=test','-c','user.email=test@example.invalid','commit','-qm','drift','--allow-empty');self.assertEqual(self.blocked('legacy','submodule-identity:wine'),[]);self.assert_shadow_removed()
    def test_policy_preserved(self):
        a=OLD[OLD.index('# patch functions'):OLD.index('CHECK_MODE=0')];b=NEW[NEW.index('# patch functions'):NEW.index('CHECK_MODE=0')];self.assertEqual(a,b)
        for prefix in ('apply_patch ','apply_all_in_dir ','require_strict_wine_patch '):
            self.assertEqual([l.strip() for l in OLD.splitlines() if l.strip().startswith(prefix)],[l.strip() for l in NEW.splitlines() if l.strip().startswith(prefix)])
        self.assertEqual(section(OLD,'staging').strip(),section(NEW,'staging').strip().removeprefix('require_stage staging '))
if __name__=='__main__':unittest.main()
