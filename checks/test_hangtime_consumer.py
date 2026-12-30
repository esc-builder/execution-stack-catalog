"""Real subprocess invocation against a contract double, not the installed Hangtime."""
import hashlib,json,pathlib,sys,tempfile,unittest
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'private-target'))
from hangtime import HangtimeControl
class TestHangtimeConsumer(unittest.TestCase):
    def test_process_and_scope(self):
        with tempfile.TemporaryDirectory() as d:
            root=pathlib.Path(d);path=root/'live'/'control.py';path.parent.mkdir()
            calls=root/'calls'
            source=f'''import json,sys,pathlib
p=pathlib.Path({str(calls)!r})
with p.open('a') as f:f.write(sys.argv[1]+'\\n')
print(json.dumps(dict(version='0.8.1',paused=False,stopped=sys.argv[1]=='stop',readable=True,steps=[dict(what='PRIVATE TITLE')],working=dict(task='PRIVATE TASK'))))
'''
            path.write_text(source);digest=hashlib.sha256(path.read_bytes()).hexdigest()
            c=HangtimeControl(path,digest)
            a=c.status();self.assertTrue(a['available']);self.assertNotIn('PRIVATE',json.dumps(a));self.assertFalse(a['stopped'])
            a=c.show();self.assertIn('not independently observed',a['last_action'])
            a=c.stop();self.assertTrue(a['stopped']);self.assertFalse(a['stack_control']);self.assertIn('not verified',a['last_action'])
            self.assertEqual(calls.read_text().splitlines(),['status','status','show','stop'])
            with self.assertRaises(ValueError):c._call('go')
            path.write_text('raise RuntimeError("must not execute")');self.assertFalse(c.status()['available'])
    def test_old_version_no_show(self):
        with tempfile.TemporaryDirectory() as d:
            path=pathlib.Path(d)/'live'/'control.py';path.parent.mkdir()
            path.write_text('import json,sys\nassert sys.argv[1] in ("status","stop")\nprint(json.dumps(dict(paused=False,stopped=False)))')
            c=HangtimeControl(path,hashlib.sha256(path.read_bytes()).hexdigest())
            self.assertIn('unavailable',c.show()['last_action'])
            self.assertIn('unknown',c.stop()['last_action'])
if __name__=='__main__':unittest.main()
