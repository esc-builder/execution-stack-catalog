"""ESC client of Hangtime's existing keyless local control.py contract.
No gate key, direct STOP-file edit, arbitrary command or desktop driver.
Owner controls only from the native tray. Status is filtered for the private UI.
"""
from __future__ import annotations
import datetime as dt
import hashlib,json,os,pathlib,re,subprocess,sys,threading
def now():return dt.datetime.now(dt.timezone.utc).isoformat()
def unknown(reason='Hangtime is not configured'):
    return dict(available=False,version=None,paused=None,stopped=None,paused_by_esc=False,readable=False,observed_at=now(),reason=reason,last_action=None,stack_control=False,worker_notice='not verified')
def normalize(value):
    if not isinstance(value,dict) or type(value.get('paused')) is not bool or type(value.get('stopped')) is not bool:raise ValueError('invalid response')
    version=value.get('version')
    if version is not None and (not isinstance(version,str) or not re.fullmatch(r'[0-9]+\.[0-9]+\.[0-9]+(?:[-.][a-zA-Z0-9.]+)?',version)):raise ValueError('invalid version')
    return dict(available=True,version=version,paused=value['paused'],stopped=value['stopped'],paused_by_esc=value.get('paused_by')=='esc',readable=value.get('readable') is True,observed_at=now(),reason=None,last_action=None,stack_control=False,worker_notice='not verified')
class HangtimeControl:
    def __init__(self,control,expected_sha256,*,python=sys.executable):
        self.path=pathlib.Path(control)
        self.python=pathlib.Path(python)
        if not self.path.is_absolute() or self.path.name!='control.py' or self.path.parent.name!='live' or not self.python.is_absolute():raise ValueError('Choose installed Hangtime live/control.py and an absolute Python binary')
        if not re.fullmatch(r'[a-f0-9]{64}',expected_sha256):raise ValueError('An approved installed control hash is required')
        self.expected=expected_sha256;self.lock=threading.RLock();self.last_action=None
        self._check()
    def _check(self):
        if not self.path.is_file() or self.path.is_symlink() or hashlib.sha256(self.path.read_bytes()).hexdigest()!=self.expected:raise ValueError('Installed Hangtime control differs from selected version')
        if not self.python.is_file():raise ValueError('Python binary missing')
    def _call(self,verb):
        if verb not in ('status','show','stop'):raise ValueError('unsupported verb')
        try:
            self._check()
            # No shell, no gate key, no argument from the page. Hangtime itself owns the effect.
            p=subprocess.run([str(self.python),'-B',str(self.path),verb],cwd=str(self.path.parent),stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=35,check=True,creationflags=0x08000000 if os.name=='nt' else 0)
            if len(p.stdout)>1024*1024:raise ValueError('response too large')
            return normalize(json.loads(p.stdout))
        except (OSError,subprocess.SubprocessError,ValueError,UnicodeError):
            return unknown('Hangtime did not return a verified state')
    def status(self):
        with self.lock:
            v=self._call('status');v['last_action']=self.last_action;return v
    def show(self):
        with self.lock:
            s=self._call('status')
            # Old versions support only status/stop. Verified explicit contract: 0.7.x–0.9.x.
            version=s['version']
            if not s['available'] or not version or not re.fullmatch(r'0\.[789]\.[0-9]+',version):
                self.last_action='Show unavailable on this version';s['last_action']=self.last_action;return s
            v=self._call('show');self.last_action='Show requested; window visibility not independently observed' if v['available'] else 'Show outcome unknown; inspect before retrying'
            v['last_action']=self.last_action;return v
    def stop(self):
        with self.lock:
            # No read-before-stop, no second system, no automatic retry or resume.
            v=self._call('stop')
            self.last_action='Hangtime stop flag observed; stack processes and Worker notification not verified' if v['available'] and v['stopped'] else 'Stop outcome unknown; inspect Hangtime before retrying'
            v['last_action']=self.last_action;return v
