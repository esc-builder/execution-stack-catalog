"""Windows-only tray shell and fixture.
Fixture mode uses a test double; target mode uses explicitly supplied local control.
"""
from __future__ import annotations
import os,pathlib,shutil,subprocess,sys,tempfile,time

def run_fixture_tray(url,control):
    return run_tray(url,control,fixture=True)

def run_target_tray(url,control=None,*,on_ready=None):
    """Private target viewer; optional existing Hangtime program control."""
    return run_tray(url,control,fixture=False,on_ready=on_ready)

def run_tray(url,control,*,fixture,on_ready=None):
    if fixture and control is None:raise ValueError('fixture control required')
    if sys.platform!='win32':raise OSError('Windows fixture shell only')
    from urllib.parse import urlsplit
    u=urlsplit(url)
    if u.scheme!='http' or u.hostname!='127.0.0.1' or not u.port or u.username or u.password or u.query or u.fragment:raise ValueError('protected local fixture URL required')
    import ctypes as C
    from ctypes import wintypes as W
    U=C.WinDLL('user32',use_last_error=True);K=C.WinDLL('kernel32',use_last_error=True);S=C.WinDLL('shell32',use_last_error=True)
    H=C.c_void_p;LR=C.c_ssize_t;SIZE=C.c_size_t;PROC=C.WINFUNCTYPE(LR,W.HWND,W.UINT,W.WPARAM,W.LPARAM)
    ENUM=C.WINFUNCTYPE(W.BOOL,W.HWND,W.LPARAM)
    def sig(lib,name,args,ret):
        f=getattr(lib,name);f.argtypes=args;f.restype=ret;return f
    def checked(value,what):
        if not value:raise OSError(C.get_last_error(),what)
        return value
    for n,a,r in [
      ('DefWindowProcW',[W.HWND,W.UINT,W.WPARAM,W.LPARAM],LR),('CreateWindowExW',[W.DWORD,W.LPCWSTR,W.LPCWSTR,W.DWORD,C.c_int,C.c_int,C.c_int,C.c_int,H,H,H,H],W.HWND),
      ('DestroyWindow',[W.HWND],W.BOOL),('PostQuitMessage',[C.c_int],None),('RegisterWindowMessageW',[W.LPCWSTR],W.UINT),
      ('LoadIconW',[H,H],W.HICON),('CreatePopupMenu',[],H),('AppendMenuW',[H,W.UINT,SIZE,W.LPCWSTR],W.BOOL),
      ('TrackPopupMenu',[H,W.UINT,C.c_int,C.c_int,C.c_int,W.HWND,H],C.c_int),('DestroyMenu',[H],W.BOOL),
      ('SetForegroundWindow',[W.HWND],W.BOOL),('ShowWindow',[W.HWND,C.c_int],W.BOOL),('IsIconic',[W.HWND],W.BOOL),('IsWindowVisible',[W.HWND],W.BOOL),
      ('GetCursorPos',[C.POINTER(W.POINT)],W.BOOL),('EnumWindows',[ENUM,W.LPARAM],W.BOOL),('GetWindowThreadProcessId',[W.HWND,C.POINTER(W.DWORD)],W.DWORD),
      ('GetClassNameW',[W.HWND,W.LPWSTR,C.c_int],C.c_int),('GetMessageW',[C.POINTER(W.MSG),W.HWND,W.UINT,W.UINT],C.c_int),
      ('TranslateMessage',[C.POINTER(W.MSG)],W.BOOL),('DispatchMessageW',[C.POINTER(W.MSG)],LR)]:
        sig(U,n,a,r)
    for n,a,r in [('GetModuleHandleW',[W.LPCWSTR],H),('CreateMutexW',[H,W.BOOL,W.LPCWSTR],H),('CloseHandle',[H],W.BOOL),
                  ('CreateJobObjectW',[H,W.LPCWSTR],H),('SetInformationJobObject',[H,C.c_int,H,W.DWORD],W.BOOL),
                  ('QueryInformationJobObject',[H,C.c_int,H,W.DWORD,C.POINTER(W.DWORD)],W.BOOL),
                  ('AssignProcessToJobObject',[H,H],W.BOOL),('TerminateProcess',[H,W.UINT],W.BOOL),('TerminateJobObject',[H,W.UINT],W.BOOL),
                  ('ResumeThread',[H],W.DWORD),('OpenProcess',[W.DWORD,W.BOOL,W.DWORD],H),('IsProcessInJob',[H,H,C.POINTER(W.BOOL)],W.BOOL)]:
        sig(K,n,a,r)
    class WNDCLASS(C.Structure):
        _fields_=[('style',W.UINT),('proc',PROC),('a',C.c_int),('b',C.c_int),('inst',H),('icon',W.HICON),('cursor',H),('back',H),('menu',W.LPCWSTR),('name',W.LPCWSTR)]
    class ICON(C.Structure):
        _fields_=[('size',W.DWORD),('win',W.HWND),('id',W.UINT),('flags',W.UINT),('msg',W.UINT),('icon',W.HICON),('tip',W.WCHAR*128),('state',W.DWORD),('mask',W.DWORD),('info',W.WCHAR*256),('ver',W.UINT),('title',W.WCHAR*64),('iflags',W.DWORD),('guid',C.c_ubyte*16),('balloon',W.HICON)]
    sig(U,'RegisterClassW',[C.POINTER(WNDCLASS)],W.WORD)
    sig(S,'Shell_NotifyIconW',[W.DWORD,C.POINTER(ICON)],W.BOOL)
    class BASIC_LIMIT(C.Structure):
        _fields_=[('per_process',C.c_longlong),('per_job',C.c_longlong),('flags',W.DWORD),('min_ws',SIZE),('max_ws',SIZE),('active_limit',W.DWORD),('affinity',SIZE),('priority',W.DWORD),('scheduling',W.DWORD)]
    class IO_COUNTERS(C.Structure):
        _fields_=[(x,C.c_ulonglong) for x in ('read_ops','write_ops','other_ops','read_bytes','write_bytes','other_bytes')]
    class EXT_LIMIT(C.Structure):
        _fields_=[('basic',BASIC_LIMIT),('io',IO_COUNTERS),('process_memory',SIZE),('job_memory',SIZE),('peak_process',SIZE),('peak_job',SIZE)]
    class ACCOUNTING(C.Structure):
        _fields_=[(x,C.c_longlong) for x in ('user','kernel','period_user','period_kernel')]+[(x,W.DWORD) for x in ('faults','total','active','terminated')]
    class STARTUPINFO(C.Structure):
        _fields_=[('cb',W.DWORD),('reserved',W.LPWSTR),('desktop',W.LPWSTR),('title',W.LPWSTR)]+[(x,W.DWORD) for x in ('x','y','x_size','y_size','x_chars','y_chars','fill','flags')]+[('show',W.WORD),('reserved2_len',W.WORD),('reserved2',H),('stdin',H),('stdout',H),('stderr',H)]
    class PROCESSINFO(C.Structure):
        _fields_=[('process',H),('thread',H),('pid',W.DWORD),('tid',W.DWORD)]
    sig(K,'CreateProcessW',[W.LPCWSTR,W.LPWSTR,H,H,W.BOOL,W.DWORD,H,W.LPCWSTR,C.POINTER(STARTUPINFO),C.POINTER(PROCESSINFO)],W.BOOL)

    def browser_path():
        # Use only known installed Chromium browsers in standard program
        # directories; the same separate profile and job guards apply.
        for rel in ('Microsoft/Edge/Application/msedge.exe',
                    'Google/Chrome/Application/chrome.exe'):
            for key in ('ProgramFiles(x86)','ProgramFiles'):
                if os.environ.get(key):
                    p=pathlib.Path(os.environ[key])/rel
                    if p.is_file():return str(p)
        raise OSError('Neither Edge nor Chrome found; no browser install or arbitrary executable fallback')
    class BrowserJob:
        """Only a separately owned browser process tree; no signed-in profile."""
        def __init__(self):self.job=None;self.profile=None
        def active(self):
            if not self.job:return 0
            a=ACCOUNTING();checked(K.QueryInformationJobObject(self.job,1,C.byref(a),C.sizeof(a),None),'query fixture browser job')
            return a.active
        def windows(self):
            hits=[]
            if not self.job:return hits
            @ENUM
            def collect(hwnd,_):
                if not U.IsWindowVisible(hwnd):return True
                cls=C.create_unicode_buffer(80);U.GetClassNameW(hwnd,cls,80)
                if cls.value!='Chrome_WidgetWin_1':return True
                pid=W.DWORD();U.GetWindowThreadProcessId(hwnd,C.byref(pid))
                p=K.OpenProcess(0x1000,False,pid.value)
                if p:
                    try:
                        yes=W.BOOL()
                        if K.IsProcessInJob(p,self.job,C.byref(yes)) and yes.value:hits.append(hwnd)
                    finally:K.CloseHandle(p)
                return True
            U.EnumWindows(collect,0);return hits
        def show(self):
            if self.job:
                hits=self.windows()
                if len(hits)==1:
                    U.ShowWindow(hits[0],9 if U.IsIconic(hits[0]) else 5)
                    # Windows may refuse; do not use synthetic keyboard or
                    # focus hacks to override its choice.
                    U.SetForegroundWindow(hits[0]);return
                if self.active():return
                self.close()
            edge=browser_path();self.profile=pathlib.Path(tempfile.mkdtemp(prefix='esc-fixture-window-' if fixture else 'esc-private-target-window-'))
            pi=PROCESSINFO();si=STARTUPINFO();si.cb=C.sizeof(si)
            try:
                self.job=checked(K.CreateJobObjectW(None,None),'create fixture browser job')
                lim=EXT_LIMIT();lim.basic.flags=0x2000 # KILL_ON_JOB_CLOSE
                checked(K.SetInformationJobObject(self.job,9,C.byref(lim),C.sizeof(lim)),'apply job cleanup guard')
                args=[edge,'--app='+url,'--user-data-dir='+str(self.profile),'--window-size=1000,760','--no-first-run','--no-default-browser-check','--disable-sync','--disable-extensions','--disable-background-networking','--disable-component-update','--no-proxy-server','--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE localhost, EXCLUDE 127.0.0.1']
                line=C.create_unicode_buffer(subprocess.list2cmdline(args))
                checked(K.CreateProcessW(edge,line,None,None,False,0x4,None,str(self.profile),C.byref(si),C.byref(pi)),'create suspended fixture browser')
                # Assign before any code executes. If Windows refuses job
                # containment, the suspended child is ended and never resumed.
                checked(K.AssignProcessToJobObject(self.job,pi.process),'contain fixture browser')
                if K.ResumeThread(pi.thread)==0xffffffff:raise OSError('resume failed')
            except Exception:
                if pi.process:K.TerminateProcess(pi.process,1)
                self.close()
                raise
            finally:
                if pi.thread:K.CloseHandle(pi.thread)
                if pi.process:K.CloseHandle(pi.process)
        def close(self):
            if self.job:
                try:
                    if self.active():checked(K.TerminateJobObject(self.job,0),'end fixture browser job')
                    deadline=time.monotonic()+5
                    while self.active() and time.monotonic()<deadline:time.sleep(.05)
                    if self.active():raise OSError('fixture browser exit unconfirmed; profile retained')
                finally:K.CloseHandle(self.job);self.job=None
            if self.profile:
                # Chromium may remove its own lockfile during cleanup.
                # Retry only this job-created profile, and never suppress a
                # remaining directory or a non-transient deletion failure.
                deadline=time.monotonic()+3
                while self.profile.exists():
                    try:
                        shutil.rmtree(self.profile)
                    except FileNotFoundError:
                        if time.monotonic()>=deadline:raise
                        time.sleep(.05)
                        continue
                    except PermissionError:
                        if time.monotonic()>=deadline:raise
                        time.sleep(.05)
                        continue
                    break
                if self.profile.exists():
                    raise OSError('fixture profile removal unconfirmed')
                self.profile=None
    # Distinct fixture window class, mutex and icon; Hangtime stays untouched.
    C.set_last_error(0);mutex=checked(K.CreateMutexW(None,False,'Local\\ESCPrivateFixtureTray' if fixture else 'Local\\ESCPrivateTargetTray'),'fixture mutex')
    if C.get_last_error()==183:K.CloseHandle(mutex);raise RuntimeError('one ESC fixture tray already running')
    job=BrowserJob();hwnd=None;icon=None;failure=[];CLICK=0x8001;taskbar=U.RegisterWindowMessageW('TaskbarCreated')
    def add_icon():
        checked(S.Shell_NotifyIconW(0,C.byref(icon)),'add fixture icon')
    def act(number):
        if number==1:job.show()
        elif number==2 and fixture:control.stop() # mock only; no actual Hangtime
        elif number==3:U.DestroyWindow(hwnd)
        elif not fixture and control is not None and number in (4,5):
            # Native owner menu only; no HTTP control endpoint.
            (control.show if number==4 else control.stop)()
    @PROC
    def hear(h,m,w,l):
        try:
            if m==taskbar and icon:add_icon()
            elif m==CLICK and l==0x202:act(1)
            elif m==CLICK and l==0x205:
                menu=checked(U.CreatePopupMenu(),'fixture menu')
                try:
                    for i,word in (((1,'Show ESC fixture'),(2,'Test stop (fictional)'),(3,'Close fixture')) if fixture else ((1,'Show ESC private target'),*(((4,'Open Hangtime'),(5,'Stop everything in Hangtime')) if control is not None else ()), (3,'Close ESC'))):U.AppendMenuW(menu,0,i,word)
                    p=W.POINT();U.GetCursorPos(C.byref(p));U.SetForegroundWindow(h)
                    choice=U.TrackPopupMenu(menu,0x122,p.x,p.y,0,h,None)
                    if choice:act(choice)
                finally:U.DestroyMenu(menu)
            elif m==0x10:U.DestroyWindow(h)
            elif m==0x02:
                if icon:S.Shell_NotifyIconW(2,C.byref(icon))
                U.PostQuitMessage(0)
            else:return U.DefWindowProcW(h,m,w,l)
        except Exception as e:
            failure.append(type(e).__name__);U.DestroyWindow(h)
        return 0
    try:
        inst=checked(K.GetModuleHandleW(None),'module handle')
        image=checked(U.LoadIconW(None,C.c_void_p(32512)),'fixture stock icon')
        name='ESCPrivateFixtureTray' if fixture else 'ESCPrivateTargetTray'
        cls=WNDCLASS(0,hear,0,0,inst,image,None,None,None,name)
        checked(U.RegisterClassW(C.byref(cls)),'register fixture class')
        hwnd=checked(U.CreateWindowExW(0x80|0x8000000,name,None,0x80000000,0,0,0,0,None,None,inst,None),'create fixture window')
        icon=ICON();icon.size=C.sizeof(icon);icon.win=hwnd;icon.id=1;icon.flags=7;icon.msg=CLICK;icon.icon=image;icon.tip='ESC private fictional fixture' if fixture else ('ESC private target — Hangtime controls' if control is not None else 'ESC private target — read only')
        add_icon()
        if on_ready is not None:on_ready()
        msg=W.MSG()
        while True:
            result=U.GetMessageW(C.byref(msg),None,0,0)
            if result==0:break
            if result<0:raise OSError('fixture message loop failed')
            U.TranslateMessage(C.byref(msg));U.DispatchMessageW(C.byref(msg))
        if failure:raise RuntimeError('fixture shell action failed: '+failure[0])
    finally:
        if icon:S.Shell_NotifyIconW(2,C.byref(icon))
        try:job.close()
        finally:K.CloseHandle(mutex)
