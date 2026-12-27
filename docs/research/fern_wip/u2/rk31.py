from rf1 import *
import tryd,re,itertools
V=[];N=[]
h='''#include "wkc2.h"
struct Sb; extern "C" { void fn_0105b108(void*); void fn_0105b068(void*); void fn_00b2f4a0(Sb*); extern u32 g_01550498_[]; }
struct Sb { u32 z[3]; u32 m_12; int m_16; void ad() { fn_0105b108(g_01550498_); m_16++; fn_0105b068(g_01550498_); } };
struct Rf { Sb* p; Rf() : p(0) {} ~Rf() { if (p) { fn_00b2f4a0(p); p = 0; } } u32 sz() SZQ { return p->m_12; } void ass(T3 Rf& o) { if (CMP) { if (p) { fn_00b2f4a0(p); p = 0; } Sb* q = o.p; p = q; if (q) q->ad(); } } };
struct Rg { u32 cur; volatile u32 beg; u32 end; };
struct Bs { Rg g; MUT u32 m_12; Rf r; u32 gb() const { return g.beg; } void sm(u32 v) { m_12 = v; } void up() const { UP } void s1(u32 b, u32 e) { g.beg = b; g.end = e; g.cur = b; } void st(T2 Rf& s, u32 off, u32 n); Bs(T1 Rf& s, u32 off, u32 n); };
inline void Bs::st(T2 Rf& s, u32 off, u32 n) { u32 z = s.sz(); if (z > off) { if (!n) n = z - off; u32 e = n + off; if (z < e) { __asm__ volatile ("tw 31,1,1"); return; } r.ass(s); STT } }
Bs::Bs(T1 Rf& s, u32 off, u32 n) { st(s, off, n); }
'''
T=[('const volatile','const volatile','const volatile'),('volatile','volatile','volatile'),('volatile','const volatile','const volatile'),('volatile','volatile','const volatile')]
for ts in T:
 for cm in ('this != &o','&o != this','(volatile Rf*)this != &o','(const volatile Rf*)this != &o'):
  if cm=='(volatile Rf*)this != &o' and ts[2]!='volatile': continue
  for mu,up,stt in (('','','g.beg = off; g.end = e; g.cur = off; sm(gb());'),('mutable','m_12 = g.beg;','g.beg = off; g.end = e; g.cur = off; up();'),('mutable','m_12 = g.beg;','s1(off, e); up();'),('mutable','m_12 = gb();','s1(off, e); up();')):
   for sq in ('const volatile','volatile'):
    if sq=='volatile' and 'const volatile' in ts: continue
    x=h
    for a,b in (('SZQ',sq),('T1',ts[0]),('T2',ts[1]),('T3',ts[2]),('CMP',cm),('MUT',mu),('UP',up),('STT',stt)): x=x.replace(a,b)
    V.append(x+'// as ._ZN2BsC1ER%s2Rfjj 00b2f978\n'%{'const volatile':'VK','volatile':'V'}[ts[0]]); N.append((ts,cm,stt,sq))
r=tryd.score('00b2f978',V,['-O3']); print([x[0] for x in r]); i=min(range(len(V)),key=lambda i:r[i][0]); print(N[i],'; '.join(r[i][1])[:900]); open(S+'/u2/f978_b.cpp','w').write(V[i])
