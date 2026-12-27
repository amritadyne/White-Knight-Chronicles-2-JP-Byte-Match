from rf1 import *
import tryd,itertools
h='''#include "wkc2.h"
struct Sb; extern "C" { void fn_0105b108(void*); void fn_0105b068(void*); void fn_00b2f4a0(Sb*); extern u32 g_01550498_[]; }
struct Sb { u32 z[3]; u32 m_12; int m_16; void ad() { fn_0105b108(g_01550498_); m_16++; fn_0105b068(g_01550498_); } };
struct Rf { Sb* volatile p; Rf() : p(0) {} ~Rf() { REL } u32 sz() const { return p->m_12; } Rf& operator=(const Rf& o) { if (this != &o) { REL Sb* q = o.p; p = q; if (q) q->ad(); } return *this; } };
'''.replace('REL','Sb* t = p; if (t) { fn_00b2f4a0(t); p = 0; }')
VV=[('u32','volatile u32','u32'),('volatile u32','volatile u32','volatile u32'),('volatile u32','volatile u32','u32'),('u32','u32','u32')]
SETS=['beg = b; end = e; cur = b;','cur = b; beg = b; end = e;','end = e; beg = b; cur = b;']
BD=['u32 z = s.sz(); if (z > off) { if (!n) n = z - off; u32 e = n + off; if (z < e) { TW return; } r = s; GS m_12 = g.gb(); }','u32 z = s.sz(); if (off >= z) return; if (n == 0) n = z - off; if (z < off + n) { TW return; } r = s; GS m_12 = g.gb();']
GS=['g.set(off, e);','g.beg = off; m_12 = g.beg; g.end = e; g.cur = off;','g.beg = off; g.end = e; g.cur = off;']
def run(addr,decl,df,sym):
 V=[];N=[]
 for vv in VV:
  for st in SETS:
   for bd in BD:
    for gs in GS:
     if gs!=GS[0] and st!=SETS[0]: continue
     b=bd.replace('TW',TW).replace('GS',gs)
     if 'off + n' in b: b=b.replace('if (z < off + n)','u32 e = off + n; if (z < e)')
     V.append(h+'struct Rg { %s cur; %s beg; %s end; void set(u32 b, u32 e) { %s } u32 gb() const { return beg; } };\n'%(vv+(st,))+'struct Bs { Rg g; u32 m_12; Rf r; void st(const Rf& s, u32 off, u32 n); Bs(const Rf& s, u32 off, u32 n); };\n'+df+' { '+b+' }\n// as '+sym+' '+addr+'\n'); N.append((vv,st,bd[:30],gs))
 r=tryd.score(addr,V,['-O3']); print([x[0] for x in r]); i=min(range(len(V)),key=lambda i:r[i][0]); print(N[i],'; '.join(r[i][1])[:1500]); open(S+'/keep/qz_%s.cpp'%addr,'w').write(V[i])
run('00b2f5a8','','void Bs::st(const Rf& s, u32 off, u32 n)','._ZN2Bs2stERK2Rfjj')
run('00b2f978','','Bs::Bs(const Rf& s, u32 off, u32 n)','._ZN2BsC1ERK2Rfjj')
