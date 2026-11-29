import json,tempfile,unittest
from pathlib import Path
from main import load,audit,compare
class Tests(unittest.TestCase):
 def setUp(self):
  self.t=tempfile.TemporaryDirectory(); self.a=Path(self.t.name)/'a.lock'; self.b=Path(self.t.name)/'b.lock'
  def write(p,v): p.write_text(json.dumps({'packages':[{'name':'vendor/lib','version':v,'license':['MIT'],'dist':{'url':'x'}}],'packages-dev':[]}))
  write(self.a,'1.0'); write(self.b,'2.0')
 def tearDown(self): self.t.cleanup()
 def test_inventory(self): self.assertEqual(audit(load(self.a))['total'],1)
 def test_compare(self): self.assertEqual(compare(self.a,self.b)['changed']['vendor/lib']['to'],'2.0')
if __name__=='__main__': unittest.main()
