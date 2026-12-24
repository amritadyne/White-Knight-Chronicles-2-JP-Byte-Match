import sys
import nb2; from nb2 import *
import nb1 as n1
n1.F.clear(); 
def body(s): return s.split('\n// as')[0].split('nop\\n");\n')[-1].replace('#include "wkc2.h"\n','')
SF='static __attribute__((noinline)) Rs* fn_00b7bf50(const char* s, u32 n) { __asm__("" : : "r"(s), "r"(n)); stub_any(); Rs* r; __asm__("" : "=r"(r)); return r; }'
PP=[p.replace('Rs* fn_00b7bf50(const char*, u32);',SF) for p in n1.__dict__['_P']]; QQ=[p.replace('Rs* fn_00b7bf50(const char*, u32);',SF) for p in n1.__dict__['_Q']]
F.clear()
from mam import main
C('00b7e554','PvPP2ObPKci',*PP)
q0=[q for q in QQ if '*out = o; o->b' not in q][:8]
X9=[]
for q in q0:
    for nm in ('o->b = b;',):
        for ty in ('bool','u8','u32','int'):
            X9.append(q.replace('const char* s, bool b, int m','const char* s, %s b, int m'%ty))
            X9.append(q.replace('const char* s, bool b, int m','const char* s, %s b, int m'%ty).replace('o->b = b; *out = o;','*out = o;').replace('Ob* o = new Ob;','Ob* o = new Ob(b);').replace('{ bool b; inline Ob()','{ bool b; inline Ob(bool x) : b(x)'))
            X9.append(q.replace('const char* s, bool b, int m','const char* s, %s b, int m'%ty).replace('o->b = b; *out = o;','o->set(b); *out = o;').replace('{ bool b; inline Ob()','{ bool b; inline void set(bool x) { b = x; } inline Ob()'))
C('00b7e84c','PvPP2ObPKcbi',*X9)
g=[p.replace('Rd d(p);','void* q = p; Rd d(q);').replace('z[35]','z[%d]'%n) for p in P0660 for n in (35,36,37)]
K('00b60660','T','Pvj',*g); K('00b607b4','T','Pvj',*g)
import re
P=[]
b0=body(nb2_aff[0]); L='t->a0 = c->b21; t->a1 = c->b4; t->a2 = c->b5; t->a3 = 1; t->a4 = c->b20; t->a8 = c->w8; t->a24 = c->w12; t->a5 = 0; t->a20 = 0; t->a6 = 0; t->a7 = 0; t->a12 = 0; t->a28 = 64; t->a16 = 0; t->a32 = 64; t->a36 = 64;'
import random; random.seed(1)
S_=[x.strip()+';' for x in L.strip(';').split(';')]
i=S_.index('t->a16 = 0;'); k=S_.index('t->a20 = 0;')
for a in range(7,16):
  for b in range(7,16):
    o=[x for x in S_ if x not in ('t->a16 = 0;','t->a20 = 0;')]; o.insert(min(a,len(o)),'t->a16 = 0;'); o.insert(min(b,len(o)),'t->a20 = 0;')
    P.append(b0.replace(L,' '.join(o)))
C('00affcec','P2TzPK2Or',*P)
if __name__=='__main__': main()
