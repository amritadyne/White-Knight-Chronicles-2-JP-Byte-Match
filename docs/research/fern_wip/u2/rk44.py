from rf1 import *
import tryd,itertools
V=[];N=[]
h='''#include "wkc2.h"
struct Ls; struct Sb;
extern "C" { void fn_00b78b70(void*, void*); void fn_00b31fa8(PT); int fn_0105ad68(void*); void fn_00bcdc40(void*); extern void* g_01551ac4; }
struct Ls { u32 z[6]; void* m_24; u32 z28; };
struct Sb BASE { MEM void* m_32; bool m_36; void* m_40; u32 m_44; u32 m_48, m_52; void* m_56; void r1() Q { if (m_32 && !m_36) fn_00bcdc40(m_32); } void r2() Q { if (m_32) { fn_0105ad68(m_32); if (!m_36) fn_00bcdc40(m_32); } } void r3() Q { if (m_56) fn_00b78b70(g_01551ac4, m_56); } void en() { m_36 = 0; m_32 = 0; m_44 = 0; m_48 = 0; } void go(); };
'''
B={'if':'if (X m_48 == 2) X r2(); else if (X m_48 > 2) X r3(); else if (X m_48 == 1) X r1(); else { __asm__ volatile ("tw 31,1,1"); EN return; } CALL EN'}
for base,mem in (('',' Ls l; '),(': Ls','')):
 for pt,arg in (('Sb*','this'),('Ls*','LL'),('void*','this'),('const void*','this'),('volatile void*','this')):
  for q in ('','const'):
   for sig in ('void Sb::go()','void f(Sb* b)','void f(Sb& b)'):
    for en in ('X en();','{ Sb* e = P; e->en(); }','((Sb*)(const Sb*)P)->en();','en2(P);'):
     m='go' in sig; amp='&b' if '&' in sig else 'b'; X='' if m else ('b.' if '&' in sig else 'b->'); P='this' if m else amp
     a={'this':P,'LL':('&'+X+'l') if mem else P}[arg]
     x=(h+'static inline void en2(volatile Sb* q) { ((Sb*)q)->en(); }\n'+sig+' { '+B['if'].replace('CALL','fn_00b31fa8(%s);'%a).replace('EN',en).replace('X ',X).replace('(P)','(%s)'%P).replace('= P;','= %s;'%P).replace(')P)',')%s)'%P)+' }\n// as '+('._ZN2Sb2goEv' if m else '._Z1f%s2Sb'%('R' if '&' in sig else 'P'))+' 00b2ea18\n').replace('BASE',base).replace('MEM',mem).replace('PT',pt).replace(' Q ',' %s '%q)
     V.append(x); N.append((base,pt,q,sig,en))
r=tryd.score('00b2ea18',V,['-O3']); print(sorted([x[0] for x in r])[:30]); i=min(range(len(V)),key=lambda i:r[i][0]); print(N[i],'; '.join(r[i][1])[:600]); open(S+'/u2/ea18.cpp','w').write(V[i])
