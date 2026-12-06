"""Single physical console line, including Windows PowerShell native children.
No console control characters are written into redirected logs.
"""
import atexit
import math
import os
import re
import shutil
import sys
import time


def duration(s):
    if s is None or not math.isfinite(s): return '--:--:--'
    s=max(0,int(s+.5)); return f'{s//3600:02d}:{s//60%60:02d}:{s%60:02d}'


def short(text, n):
    if len(text)<=n: return text
    if n<=3: return text[:max(0,n)]
    a=(n-1)//2
    return text[:a]+'…'+text[-(n-1-a):]


def format_line(label,total,n,unit,eta,extra='',width=120):
    """Reserve room for exact counts, ETA and loss before label/bar/details.
    Width is in terminal cells (our labels and blocks are single-cell characters).
    For extremely narrow terminals a complete line is used in log mode instead.
    """
    ratio=min(1,max(0,n/total)) if total else 1
    pct=f'{100*ratio:6.2f}%'; remaining=max(0,total-n)
    extra=' '.join(str(extra).split())
    # Preserve loss in training even when the other statistics must be elided.
    match=re.search(r'(?:^| )loss=\S+',extra)
    loss=match.group().strip() if match else ''
    rest=(extra[:match.start()]+extra[match.end():]).strip() if match else extra
    def assemble(name,b,core,details):
        blocks=int(b*ratio)
        return f'{name} [{"█"*blocks}{"░"*(b-blocks)}] {core}'+(' '+details if details else '')
    core=f'{pct} {n:,}/{total:,} {unit} remaining={remaining:,} ETA={eta}'
    full=assemble(label,25,core,extra)
    if len(full)<=width: return full
    u={'bytes':'B','records':'rec','positions':'pos','target tokens':'tok','checks':'chk','epochs':'ep','models':'mdl','checkpoint':'ckpt','build':'build'}.get(unit,unit)
    core=f'{pct} {n}/{total} {u} rem={remaining} ETA={eta}'
    # Compact representation still uses exact integer counts.
    if len(assemble('X',3,core,loss))>width:
        core=f'{pct.strip()} {n}/{total} -{remaining} ETA={eta}'
    if len(assemble('X',1,core,loss))>width:
        return None
    # Preserve phase identity and aim for a useful bar, not a very long label.
    phase=re.search(r'(train|verify|validate)$',label)
    small_core=f'{pct.strip()} {n}/{total} -{remaining} ETA={eta}'
    if phase and len(assemble(label,6,core,loss))>width:
        candidates=[label.removeprefix('Epoch '),phase.group()]
        options=[(name,c) for name in candidates for c in (core,small_core) if len(assemble(name,3,c,loss))<=width]
        if options: label,core=options[0]
        else:
            label={'train':'train','verify':'verify','validate':'val'}[phase.group()]
            core=small_core
    # Preserve label and mandatory metrics; shorten only optional display text.
    b=6 if len(assemble('X',6,core,loss))<=width else 3
    if len(assemble('X',b,core,loss))>width: b=1
    if phase and len(assemble(label,b,core,loss))>width:
        if len(assemble(label,3,core,loss))<=width: b=3
        elif len(assemble(label,1,core,loss))<=width: b=1
    label_room=width-len(assemble('',b,core,loss))
    name=short(label,max(1,label_room))
    while b<25 and len(assemble(name,b+1,core,loss))<=width: b+=1
    line=assemble(name,b,core,loss)
    if rest and len(line)+len(rest)+1<=width: line+=' '+rest
    return line


class WindowsConsole:
    """Write Unicode straight to the attached console, bypassing PS text piping.
    Open CONOUT$ only when the launcher explicitly requests interactive output.
    """
    def __init__(self):
        import ctypes as c
        from ctypes import wintypes as w
        self.c=c; self.w=w
        class Coord(c.Structure): _fields_=[('X',c.c_short),('Y',c.c_short)]
        class Rect(c.Structure): _fields_=[('Left',c.c_short),('Top',c.c_short),('Right',c.c_short),('Bottom',c.c_short)]
        class Info(c.Structure): _fields_=[('dwSize',Coord),('dwCursorPosition',Coord),('wAttributes',w.WORD),('srWindow',Rect),('dwMaximumWindowSize',Coord)]
        self.Info=Info; self.k=c.WinDLL('kernel32',use_last_error=True)
        self.k.CreateFileW.argtypes=[w.LPCWSTR,w.DWORD,w.DWORD,w.LPVOID,w.DWORD,w.DWORD,w.HANDLE]; self.k.CreateFileW.restype=w.HANDLE
        self.k.GetConsoleScreenBufferInfo.argtypes=[w.HANDLE,c.POINTER(Info)]; self.k.GetConsoleScreenBufferInfo.restype=w.BOOL
        self.k.WriteConsoleW.argtypes=[w.HANDLE,w.LPCWSTR,w.DWORD,c.POINTER(w.DWORD),w.LPVOID]; self.k.WriteConsoleW.restype=w.BOOL
        self.k.CloseHandle.argtypes=[w.HANDLE]; self.k.CloseHandle.restype=w.BOOL
        self.handle=self.k.CreateFileW('CONOUT$',0xC0000000,3,None,3,0,None)
        if self.handle in (None,c.c_void_p(-1).value): raise OSError('No attached Windows console')
        try: self.columns()
        except OSError: self.close(); raise
    def columns(self):
        info=self.Info()
        if not self.k.GetConsoleScreenBufferInfo(self.handle,self.c.byref(info)): raise OSError('Console size unavailable')
        return min(info.dwSize.X,info.srWindow.Right-info.srWindow.Left+1)
    def write(self,text):
        written=self.w.DWORD()
        if not self.k.WriteConsoleW(self.handle,text,len(text),self.c.byref(written),None): raise OSError('Console write failed')
    def close(self):
        if self.handle is not None: self.k.CloseHandle(self.handle); self.handle=None


class Progress:
    _active=None
    def __init__(self,label,total,unit='records'):
        self.label=str(label); self.total=total; self.unit=unit; self.start=time.monotonic(); self.last=None; self.last_log=None; self.width=0; self.finished=False; self.n=0; self.extra=''; self.heading=False
        self.stream=sys.stdout; self.console=None
        if os.name=='nt' and (self.stream.isatty() or os.environ.get('KRAKEN_CONSOLE_PROGRESS')=='1'):
            try: self.console=WindowsConsole()
            except OSError: pass
        self.interactive=self.console is not None or self.stream.isatty()
        self.update(0,force=True)
    def _write(self,text):
        if self.console is not None: self.console.write(text)
        else: self.stream.write(text); self.stream.flush()
    def _columns(self):
        return self.console.columns() if self.console is not None else shutil.get_terminal_size((120,25)).columns
    def _break(self):
        if self.width: self._write('\r\n' if self.console is not None else '\n'); self.width=0
    def _release(self):
        if self.console is not None: self.console.close(); self.console=None
    def update(self,n,extra='',force=False):
        if self.finished: return
        self.n=n; self.extra=extra; now=time.monotonic(); final=n>=self.total
        if not force and not final and self.last is not None and now-self.last<.5: return
        self.last=now
        eta=duration(0 if final else (self.total-n)*(now-self.start)/n if n else None)
        if Progress._active is not None and Progress._active is not self:
            Progress._active._break(); Progress._active=None
        if self.interactive:
            columns=self._columns(); width=max(1,columns-1)
            line=format_line(self.label,self.total,n,self.unit,eta,extra,width)
            if line is not None:
                # Print complete phase name once if the live label had to be abbreviated.
                if self.last_log is None and not self.heading and self.width==0 and not line.startswith(self.label+' ['):
                    self._break(); self._write(self.label+ ('\r\n' if self.console is not None else '\n')); self.heading=True
                padding=min(width,max(self.width,len(line)))
                self._write('\r'+line.ljust(padding))
                self.width=padding; Progress._active=self
                if final: self._break()
            else:
                # Too narrow for even the minimal exact representation; do not wrap a live CR bar.
                self._break(); self._log(n,eta,extra,final,now)
        else: self._log(n,eta,extra,final,now)
        if final:
            self.finished=True
            if Progress._active is self: Progress._active=None
            self._release()
    def _log(self,n,eta,extra,final,now):
        # Non-terminal output must consist of complete lines, never raw CR frames.
        if final or self.last_log is None or now-self.last_log>=30:
            self._write(format_line(self.label,self.total,n,self.unit,eta,extra,100000)+('\r\n' if self.console is not None else '\n')); self.last_log=now
    def done(self,extra=''): self.update(self.total,extra,True)


def finish_active():
    if Progress._active is not None:
        p=Progress._active
        try: p._break()
        finally: p._release(); Progress._active=None

atexit.register(finish_active)
# Do not allow an uncaught exception to begin halfway through a progress line.
_previous_excepthook=sys.excepthook
def _excepthook(typ,value,tb):
    finish_active()
    _previous_excepthook(typ,value,tb)
sys.excepthook=_excepthook
