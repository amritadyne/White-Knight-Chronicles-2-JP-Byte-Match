from alt import *
def pre(K): return '#include "wkc2.h"\nstruct Rg { u16 a, b; }; struct Ts { union { struct { char z[12]; Rg e4[4]; Rg e[25]; } ; struct { char y[102]; u16 m_102; char x2[18]; u16 m_122; char x[8]; int m_132; }; }; }; extern "C" { extern u16 g_0141c66a_[]; }\n'
al='int q = p->m_132++; Rg g = { K, g_0141c66a_[K] }; p->e[q] = g; *w = q;'
al2='int q = p->m_132++; Rg* g = &p->e[q]; g->a = K; g->b = g_0141c66a_[K]; *w = q;'
al3='int q = p->m_132++; p->e[q].a = K; p->e[q].b = g_0141c66a_[K]; *w = q;'
IN=[]
for a in (al,al2,al3):
 for t in ('u16 i = *w; if (i > 15) { %s i = q; } return (char*)p + p->e[i].b;','int i = *w; if (i > 15) { %s i = (u16)q; } return (char*)p + p->e[i].b;','u16 i = *w; if (i > 15) { %s i = *w; } return (char*)p + p->e[i].b;'):
  IN.append(t%a)
V=[];W=[]
FL_=['struct Bf { u8 z : 4; u8 a : 1; u8 b : 1; u8 c : 1; u8 d : 1; };']
for x in IN:
  h=pre(5)+'static inline void* at(Ts* p, u16* w) { %s }\n'
  X=x.replace('K','5')
  V.append(h%X+'void f(Ts* p, u32 a) { *(u8*)at(p, &p->m_102) = (a & 1) << 3 | (a >> 8 & 1) << 2 | (a >> 16 & 1) << 1 | (a >> 24 & 1); }\n// as ._Z1fP2Tsj 00afffd0\n')
  V.append(h%X+'void f(Ts* p, u32 a) { u8 v = (a >> 8 & 1) << 2 | (a >> 16 & 1) << 1 | (a >> 24 & 1) | (a & 1) << 3; *(u8*)at(p, &p->m_102) = v; }\n// as ._Z1fP2Tsj 00afffd0\n')
  V.append(h%X+'struct Bf { u8 z : 4; u8 a : 1; u8 b : 1; u8 c : 1; u8 d : 1; };\nvoid f(Ts* p, u32 a) { u8 v = (a & 1) << 3 | ((a >> 8 & 1) << 2 | (a >> 16 & 1) << 1 | (a >> 24 & 1)); u8* o = (u8*)at(p, &p->m_102); *o = v; }\n// as ._Z1fP2Tsj 00afffd0\n')
  X=x.replace('K','15')
  F='switch (m) { case 0x8007: return 1; case 0x8008: return 2; case 0x800a: return 3; case 0x800b: return 4; } return 0;'
  for ty in ('struct Fl { u8 a, b; };','struct Fl { u16 a : 8; u16 b : 8; };'):
   W.append(h%X+ty+'\nstatic inline u8 fl(int m) { %s }\nvoid f(Ts* p, int s, int d) { Fl r; r.b = fl(d); r.a = fl(s); *(Fl*)at(p, &p->m_122) = r; }\n// as ._Z1fP2Tsii 00b0055c\n'%F)
run('00afffd0',V,900); run('00b0055c',W,900)
