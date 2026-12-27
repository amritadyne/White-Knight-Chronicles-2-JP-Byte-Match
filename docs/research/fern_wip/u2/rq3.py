from rp1 import *
import itertools
H='''#include "wkc2.h"
#define TR __asm__ volatile ("tw 31,1,1");
struct Tt { u32 x[192]; u32 m_768; u32 y[2]; u16 gen; u8 m_782; u8 z; };
struct Pl { u32 n; int y[2]; Tt* t; u32 fi(u32 h) { u32 i = h >> 16; if (i >= n) { TR } if (t[i].gen == (u16)h) return i; return n; } u32 fj(u32 h) { u32 i = h >> 16; if (i >= n) TR return t[i].gen == (h & 0xffff) ? i : n; } u32 fk(u32 h) { u32 i = h >> 16; if (at(i).gen == (u16)h) return i; return n; } Tt& at(u32 k) { if (k >= n) { TR } return t[k]; } };
'''
V=[]
for fi in ('fi','fj','fk'):
 for o in itertools.permutations(('t->m_782 = 0;','t->gen = 0;','t->m_768 = 0;')):
  for g in ('u32 i = p->FI(*h); Tt* t = &p->at(i);','Tt* t = &p->at(p->FI(*h));','u32 k = *h; Tt* t = &p->at(p->FI(k));'):
   for sg in ('Pl** pp, u32* h','volatile u32* h'):
    if 'vol' in sg: continue
    V.append(H+'void f(%s) { Pl* p = *pp; %s %s *h = 0; }\n// as ._Z1fPP2PlPj 00b2aba4\n'%(sg,g.replace('FI',fi),' '.join(o)))
go('00b2aba4',V)
