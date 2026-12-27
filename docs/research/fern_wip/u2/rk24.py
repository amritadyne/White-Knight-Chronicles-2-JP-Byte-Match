from rf1 import *
import tryd,itertools
h='''#include "wkc2.h"
struct Sb; extern "C" { void fn_0105b108(void*); void fn_0105b068(void*); void fn_00b2f4a0(Sb*); extern u32 g_01550498_[]; }
struct Sb { u32 z[3]; u32 m_12; int m_16; void ad() { fn_0105b108(g_01550498_); m_16++; fn_0105b068(g_01550498_); } };
struct Rf { Sb* p; Rf() : p(0) {} ~Rf() { if (p) { fn_00b2f4a0(p); p = 0; } } u32 sz() const volatile { return p->m_12; } void ass(const volatile Rf& o) { if (this != &o) { if (p) { fn_00b2f4a0(p); p = 0; } Sb* q = o.p; p = q; if (q) q->ad(); } } };
'''
# beg/cur volatile choices; store statement forms
VV=[('u32','volatile u32','u32'),('volatile u32','volatile u32','u32'),('volatile u32','volatile u32','volatile u32')]
import itertools
ST=['g.beg = off;','m_12 = g.beg;','g.end = e;','g.cur = off;']
OR=[p for p in itertools.permutations(range(4)) if p.index(0)<p.index(1)]
def run(addr,df,sym):
 V=[];N=[]
 for vv in VV:
  for od in OR:
   for z in ('u32 z = s.sz(); if (z > off) {','u32 z = s.sz(); if (off < z) {'):
     b=z+' if (!n) n = z - off; u32 e = n + off; if (z < e) { '+TW+' return; } r.ass(s); '+' '.join(ST[k] for k in od)+' }'
     V.append(h+'struct Rg { %s cur; %s beg; %s end; };\n'%vv+'struct Bs { Rg g; u32 m_12; Rf r; void st(const volatile Rf& s, u32 off, u32 n); Bs(const volatile Rf& s, u32 off, u32 n); };\n'+df+' { '+b+' }\n// as '+sym+' '+addr+'\n'); N.append((vv,od,z[-15:]))
 r=tryd.score(addr,V,['-O3']); print([x[0] for x in r]); i=min(range(len(V)),key=lambda i:r[i][0]); print(N[i],'; '.join(r[i][1])[:1500]); open(S+'/keep/qz_%s.cpp'%addr,'w').write(V[i])
run('00b2f5a8','void Bs::st(const volatile Rf& s, u32 off, u32 n)','._ZN2Bs2stERVK2Rfjj')
run('00b2f978','Bs::Bs(const volatile Rf& s, u32 off, u32 n)','._ZN2BsC1ERVK2Rfjj')
