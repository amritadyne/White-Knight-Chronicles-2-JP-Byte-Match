# run.py [A B]: convert the listed functions, score them; writes build/menu/ui.out
import subprocess,sys,re
sys.path.insert(0,'tools/research/menu'); import conv as ui,rob,rawt,absx,vary,shutil
from concurrent.futures import ThreadPoolExecutor
L=[l.split()[0] for l in open(__import__('os').environ.get('LIST','build/menu/list.txt')).read().split('\n')[1:] if l]
if len(sys.argv)>2: L=L[int(sys.argv[1]):int(sys.argv[2])]
def sc(a):
    import fast; q_='build/menu/src/%s.cpp'%a; src_=open(q_).read(); t=fast.run(src_)
    if (' 1/1 ' in t or 'SOLVED' in t) and '@{' in src_: open(q_,'w').write(vary.resolve(src_))
    e=[l for l in t.split('\n') if 'error' in l]; m=re.search(r'/([01]\.\d{3})',t)
    if ' 1/1 ' in t or 'SOLVED' in t: return '0',''
    return (None,e) if e or not m else (m[1],'')
def f(a):
    e=['none']; import os
    for c in (False,1,2):
        try: ui.conv(a,True,c); x,e=sc(a)
        except Exception as ex: e=['EXC '+repr(ex)[:80]]; x=None
        if x is None and c==2 and os.path.exists('build/menu/src/%s.cpp'%a):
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
            if float(x)>.08:
                try:
                    t0=open(q).read(); open(q,'w').write(rawt.raw(a)); y,_=sc(a)
                    if y is not None and float(y)<float(x)-.01:
                        if float(y)==0: shutil.copy(q,'build/try/ti/done/%s.cpp'%a)
                        return a,y,3
                except Exception: pass
                open(q,'w').write(t0)
            return a,x,int(c)
    if os.path.exists('build/try/f_%s.cpp'%a):
        q='build/menu/src/%s.cpp'%a
        try:
            open(q,'w').write(rawt.raw(a)); x,e2=sc(a)
            if x is not None: return a,x,3
            e=e2
        except Exception: pass
    return a,(e[0][:170] if e else 'err ?'),len(e)
import os
L=[a for a in L if not os.path.exists('build/try/ti/done/%s.cpp'%a)]
o_=os.environ.get('OUT','build/menu/scores.txt'); dn={l.split(' | ')[0] for l in open(o_)} if os.environ.get('APPEND') and os.path.exists(o_) else set(); L=[a for a in L if a not in dn]
O=open(o_,'a' if dn else 'w')
def g(a):
    try: r=f(a)
    except Exception as ex: r=(a,'EXC '+repr(ex)[:80].replace('|','/'),0)
    O.write(' | '.join(map(str,r))+'\n'); O.flush()
with ThreadPoolExecutor(int(os.environ.get('J','4'))) as ex: list(ex.map(g,L))
