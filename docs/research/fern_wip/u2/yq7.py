from alt import *
F='switch (m) { case 0x8007: return 1; case 0x8008: return 2; case 0x800a: return 3; case 0x800b: return 4; } return 0;'
V=[]
for rt in ('u8','int'):
 for ty in ('struct Fl { u8 a, b; };','struct Fl { u16 a : 8; u16 b : 8; };'):
  for hd in ('u16* w = &p->m_122; int i = *w;','u16* w = &p->m_122; u16 i = *w;','int i = p->m_122;'):
   for g in ('extern u16 g_0141c66a_[];|g_0141c66a_[15]','extern Gx g_0141c66a_;|g_0141c66a_.m_30'):
    for r2 in ('u8 b = fl(d); r.a = fl(s); r.b = b;','r.b = fl(d); r.a = fl(s);'):
     gd,ge=g.split('|')
     pre='#include "wkc2.h"\n%s\nstruct Rg { u16 a, b; }; struct Ts { char z[12]; Rg e[27]; char y[2]; u16 m_122; char x[8]; int m_132; }; struct Gx { char z[30]; u16 m_30; }; extern "C" { %s }\nstatic inline %s fl(int m) { %s }\n'%(ty,gd,rt,F)
     st='*w' if '*w' in hd else 'p->m_122'
     V.append(pre+'void f(Ts* p, int s, int d) { Fl r; %s %s if (i > 15) { int q = p->m_132++; p->e[q + 4].a = 15; p->e[q + 4].b = %s; %s = q; i = (u16)q; } *(Fl*)((char*)p + p->e[i + 4].b) = r; }\n// as ._Z1fP2Tsii 00b0055c\n'%(r2,hd,ge,st))
run('00b0055c',V,1300)
