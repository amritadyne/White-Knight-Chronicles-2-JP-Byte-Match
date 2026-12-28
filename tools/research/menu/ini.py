# static initializers by hand: I(addr, text with alternatives @{a@|b@}); tries all, keeps best in build/menu/ini/
import sys,re,itertools
sys.path.insert(0,'tools')
from staticinit import compile_texts, exact, F, initializers
from pathlib import Path
import staticinit
HA='''#include "wkc2.h"
extern "C" { void fn_00bc2ea0(void*); void fn_00bc2eb0(void*); void fn_00bc2ec0(void*); void fn_00bc2ed0(void*); }
struct A { char c; A() { fn_00bc2ea0(this); } ~A() { fn_00bc2ed0(this); } };
struct B { char c; B() { fn_00bc2eb0(this); } ~B() { fn_00bc2ec0(this); } };
'''
def exp(t):
    p=re.split(r'@\{(.*?)@\}',t,flags=re.S)
    ch=[[x] if i%2==0 else x.split('@|') for i,x in enumerate(p)]
    return [''.join(c) for c in itertools.product(*ch)][:300]
O=Path('build/menu/ini'); O.mkdir(exist_ok=True)
def I(a,t,h=HA):
    a=int(a,16); v=exp(h+t); r=compile_texts({(a,i):x for i,x in enumerate(v)},['-O2'])
    best=None
    for (b,i),d in r.items():
        if isinstance(d,str):
            err=d; continue
        e,f=exact(a,d)
        if best is None or (e,f)>best[:2]: best=(e,f,i)
    if best is None: print('%08x FAIL'%a, err[:400]); return
    q=O/('sc_%08x'%a); old=float(q.read_text()) if q.exists() else 0; sc=101 if best[0] else best[1]
    if sc>old: q.write_text(str(sc)); (O/('init_%08x.cpp'%a)).write_text(v[best[2]]+'\n// as ._Z41__static_initialization_and_destruction_0ii %08x\n'%a); print('%08x %s %.1f #%d'%(a,'EXACT' if best[0] else '',best[1],best[2]))
