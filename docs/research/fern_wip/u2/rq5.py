from rp1 import *
import itertools,bat
s=open(S+'/u2/last_00b2aba4.cpp').read(); a='void f('; H=s[:s.index(a)]; V=[]
for ty in ('u32 m_768;','int m_768;','void* m_768;'):
 for o in ('t->m_782 = 0; t->gen = t->m_768 = 0; *h = 0;','t->m_782 = 0; t->m_768 = t->gen = 0; *h = 0;','t->rs(); *h = 0;','t->rs(); clr(h);','t->m_782 = 0; int z = 0; t->gen = z; t->m_768 = z; *h = 0;','t->rs2(0); *h = 0;','t->rs2(0); clr(h);','t->rs3(); clr2(*h);','t->m_782 = false; t->gen = 0; t->m_768 = 0; clr2(*h);','t->rs(); clr3(h);'):
  if 'void' in ty and ('z;' in o or '= t->' in o): continue
  h=H.replace('u32 m_768;',ty).replace('u8 m_782; u8 z;','bool m_782; u8 z; void rs() { m_782 = 0; gen = 0; m_768 = 0; } void rs2(int v) { m_782 = v; gen = v; m_768 = ('+ty.split()[0]+')v; } void rs3() { m_782 = 0; gen = 0; m_768 = 0; }')
  h+='static inline void clr(u32* h) { *h = 0; } static inline void clr2(u32& h) { h = 0; } static inline void clr3(volatile void* h) { *(u32*)h = 0; }\n'
  for t in ('u32 i = p->fi(*h); Tt* t = &p->at(i);','Tt* t = &p->at(p->fi(*h));'):
    V.append(h+'void f(Pl** pp, u32* h) { Pl* p = *pp; %s %s }\n// as ._Z1fPP2PlPj 00b2aba4\n'%(t,o)); V.append(V[-1].replace('bool m_782','u8 m_782'))
r,D=bat.score('00b2aba4',V,fl=['-O3']); i=r.index(min(r)); print(sorted(r)[:9]); bat.show('00b2aba4',D[i],400); print(V[i][-330:])
if min(r)==0: open(S+'/gm/o3_00b2aba4.cpp','w').write(V[i])
