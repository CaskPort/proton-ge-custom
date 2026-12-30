#!/usr/bin/env python3
"""Actual local Git repositories/submodules only; old update succeeds with missing nested pin."""
import importlib.util
import os
from pathlib import Path
import shutil
import subprocess as sp
import tempfile
import unittest
P=Path(__file__).resolve().parents[1]/'scripts/verify-submodule-pins.py'
spec=importlib.util.spec_from_file_location('pins',P);pins=importlib.util.module_from_spec(spec);spec.loader.exec_module(pins)
GIT=shutil.which('git')
if not GIT:raise RuntimeError('git required')
def g(path,*args):
 return sp.check_output([GIT,'-C',str(path),'-c','user.name=test','-c','user.email=test@example.invalid','-c','protocol.file.allow=always',*args],stderr=sp.PIPE,text=True).strip()
class Gate(unittest.TestCase):
 def setUp(self):
  t=tempfile.TemporaryDirectory();self.addCleanup(t.cleanup);self.d=Path(t.name)
  self.leaf,self.mid,self.root=(self.d/n for n in ('leaf','mid','root'))
  for p in (self.leaf,self.mid,self.root):
   p.mkdir();g(p,'init','-q');(p/'fixture.txt').write_text('base');(p/'.gitignore').write_text('ignored.txt\n');g(p,'add','.');g(p,'commit','-qm','base')
  g(self.mid,'submodule','add','-q',str(self.leaf),'leaf');g(self.mid,'config','-f','.gitmodules','submodule.leaf.update','none');g(self.mid,'add','.gitmodules','leaf');g(self.mid,'commit','-qm','nested disabled')
  g(self.root,'submodule','add','-q',str(self.mid),'mid');g(self.root,'commit','-qam','pin')
  self.head=g(self.root,'rev-parse','HEAD');self.child=self.root/'mid';self.nested=self.child/'leaf'
 def initialize(self):g(self.root,'submodule','update','--init','--checkout','--recursive')
 def test_old_update_false_pass_and_new_valid(self):
  # Actual existing update completes even though a nested checkout was skipped.
  g(self.root,'submodule','update','--init','--filter=tree:0','--recursive')
  self.assertTrue(any(line.startswith('-') and 'mid/leaf' in line for line in g(self.root,'submodule','status','--recursive').splitlines()))
  with self.assertRaises(pins.PinError):pins.verify(self.root,self.head)
  self.assertFalse((self.nested/'.git').exists())
  self.initialize();head,rows=pins.verify(self.root,self.head);self.assertEqual(head,self.head);self.assertEqual([r[0] for r in rows],['mid','mid/leaf']);self.assertEqual(g(self.root,'status','--porcelain'),'')
 def test_direct_wrong_revision(self):
  self.initialize();g(self.child,'commit','-qm','different','--allow-empty')
  with self.assertRaisesRegex(pins.PinError,'Gitlink mismatch'):pins.verify(self.root)
 def test_nested_wrong_revision(self):
  self.initialize();g(self.nested,'commit','-qm','different','--allow-empty')
  with self.assertRaisesRegex(pins.PinError,'mid/leaf'):pins.verify(self.root)
 def test_staged_gitlink_does_not_redefine_head(self):
  self.initialize();g(self.child,'commit','-qm','different','--allow-empty');g(self.root,'add','mid')
  status=g(self.root,'submodule','status','--recursive');self.assertFalse(status.startswith('+'))
  with self.assertRaisesRegex(pins.PinError,'Gitlink mismatch'):pins.verify(self.root)
 def test_missing_or_plain_checkout(self):
  self.initialize();shutil.rmtree(self.nested)
  with self.assertRaisesRegex(pins.PinError,'missing checkout'):pins.verify(self.root)
  self.nested.mkdir()
  with self.assertRaisesRegex(pins.PinError,'not the intended Git root'):pins.verify(self.root)
 def test_symlink_checkout(self):
  self.initialize();other=self.d/'other';self.nested.rename(other);self.nested.symlink_to(other,target_is_directory=True)
  with self.assertRaisesRegex(pins.PinError,'invalid checkout path'):pins.verify(self.root)
 def test_dirty_checkout_old_update_also_succeeds(self):
  self.initialize();p=self.nested/'fixture.txt';p.write_text('local change');g(self.root,'submodule','update','--init','--filter=tree:0','--recursive')
  with self.assertRaisesRegex(pins.PinError,'not pristine'):pins.verify(self.root)
  self.assertEqual(p.read_text(),'local change');p.write_text('base')
  for name in ('untracked.txt','ignored.txt'):
   with self.subTest(name=name):
    f=self.nested/name;f.write_text('local data')
    with self.assertRaisesRegex(pins.PinError,'not pristine'):pins.verify(self.root)
    self.assertEqual(f.read_text(),'local data');f.unlink()
  self.assertEqual(len(pins.verify(self.root)[1]),2)
 def test_space_path(self):
  self.initialize();g(self.root,'submodule','add','-q',str(self.leaf),'path with space');g(self.root,'commit','-qam','space pin');self.assertIn('path with space',dict(pins.verify(self.root)[1]))
 def test_wrong_root_and_cli_result(self):
  self.initialize()
  with self.assertRaisesRegex(pins.PinError,'root HEAD differs'):pins.verify(self.root,'0'*40)
  p=sp.run([os.sys.executable,'-B',str(P),'--repo',str(self.root),'--expected-head',self.head],text=True,capture_output=True)
  self.assertEqual(p.returncode,0,p.stderr);self.assertIn('count=2',p.stdout)
  p=sp.run([os.sys.executable,'-B',str(P),'--repo',str(self.root),'--expected-head','0'*40],text=True,capture_output=True)
  self.assertEqual(p.returncode,1);self.assertNotIn('SUBMODULE_PINS_VERIFIED',p.stdout)
if __name__=='__main__':unittest.main()
