# run.py [A B]: convert the listed functions, score them; writes build/menu/ui.out
import subprocess,sys,re
sys.path.insert(0,'tools/research/menu'); import conv as ui,rob,absx,vary,shutil
from concurrent.futures import ThreadPoolExecutor
L=[l.split()[0] for l in open(__import__('os').environ.get('LIST','build/menu/list.txt')).read().split('\n')[1:] if l]
if len(sys.argv)>2: L=L[int(sys.argv[1]):int(sys.argv[2])]
def sc(a):
    r=subprocess.run([sys.executable,'tools/research/tpl.py','build/menu/src/%s.cpp'%a,'-d'],capture_output=True,text=True); t=r.stdout+r.stderr
    e=[l for l in t.split('\n') if 'error' in l]; m=re.search(r'/([01]\.\d{3})',t)
    if ' 1/1 ' in t or 'SOLVED' in t: return '0',''
    return (None,e) if e or not m else (m[1],'')
def f(a):
    best=None
    for c in (False,1,2):
        try: ui.conv(a,True,c); x,e=sc(a)
        except Exception as ex: return a,'EXC '+repr(ex)[:80],0
        if x is None and c==2:
            q='build/menu/src/%s.cpp'%a; t0=open(q).read()
            for fn in (lambda t:rob.robust(t),lambda t:rob.fixcasts(rob.robust(t),0)):
                try: open(q,'w').write(fn(t0)); y,e2=sc(a)
                except Exception: continue
                if y is not None: x,e=y,e2; break
            else: open(q,'w').write(t0)
        if x is not None:
            q='build/menu/src/%s.cpp'%a
            if float(x)>0:
                t0=open(q).read(); t1=absx.oneexit(t0)
                if t1!=t0:
                    open(q,'w').write(t1); y,_=sc(a)
                    if y is not None and float(y)<float(x): x=y
                    else: open(q,'w').write(t0)
            if float(x)==0: shutil.copy(q,'build/try/ti/done/%s.cpp'%a)
            return a,x,int(c)
    return a,(e[0][:170] if e else 'err ?'),len(e)
import os
L=[a for a in L if not os.path.exists('build/try/ti/done/%s.cpp'%a)]
O=open(os.environ.get('OUT','build/menu/scores.txt'),'w')
def g(a):
    r=f(a); O.write(' | '.join(map(str,r))+'\n'); O.flush()
with ThreadPoolExecutor(int(os.environ.get('J','4'))) as ex: list(ex.map(g,L))
