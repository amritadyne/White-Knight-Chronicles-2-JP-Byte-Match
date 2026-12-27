from alt import *
pre='#include "wkc2.h"\nstruct Rg { u16 a, b; }; struct Ts { union { struct { char z[12]; Rg e4[4]; Rg e[25]; } ; struct { char y[102]; u16 m_102; char x2[18]; u16 m_122; char x[8]; int m_132; }; }; }; extern "C" { extern u16 g_0141c66a_[]; }\n'
B='u16 i = *w; if (i > 15) { int q = p->m_132++; Rg g = { K, g_0141c66a_[K] }; p->e[q] = g; *w = q; i = q; } return %s;'
V=[];W=[]
for ret in ('(char*)p + p->e[i].b','&((char*)p)[p->e[i].b]','(void*)((u32)p + p->e[i].b)'):
 h=pre+'static inline void* at(Ts* p, u16* w) { %s }\n'%(B%ret)
 for bf in ('union Bf { struct { u8 z : 4, a : 1, b : 1, c : 1, d : 1; }; u8 w; };','struct Bf { u8 z : 4, a : 1, b : 1, c : 1, d : 1; };'):
  for body in ('Bf v; v.z = 0; v.a = a; v.b = a >> 8; v.c = a >> 16; v.d = a >> 24; *(Bf*)at(p, &p->m_102) = v;','Bf v; v.z = 0; v.d = a >> 24; v.c = a >> 16; v.b = a >> 8; v.a = a; *(Bf*)at(p, &p->m_102) = v;'):
   V.append(h.replace('K','5')+bf+'\nvoid f(Ts* p, u32 a) { %s }\n// as ._Z1fP2Tsj 00afffd0\n'%body)
 for e in ('(a >> 24 & 1) | (a >> 16 & 1) << 1 | (a >> 8 & 1) << 2 | (a & 1) << 3',):
  for body in ('u32 v = %s; *(u8*)at(p, &p->m_102) = v;','u8 v = %s; *(u8*)at(p, &p->m_102) = v;','u8* o = (u8*)at(p, &p->m_102); *o = %s;','u32 v = (a >> 8 & 1) << 2 | (a >> 16 & 1) << 1; v |= a >> 24 & 1; u32 k = (a & 1) << 3; *(u8*)at(p, &p->m_102) = k | v;','u32 k = (a & 1) << 3; u32 v = (a >> 8 & 1) << 2 | (a >> 16 & 1) << 1; v |= a >> 24 & 1; *(u8*)at(p, &p->m_102) = k | v;'):
   V.append(h.replace('K','5')+'void f(Ts* p, u32 a) { %s }\n// as ._Z1fP2Tsj 00afffd0\n'%(body%e if '%s' in body else body))
 F='switch (m) { case 0x8007: return 1; case 0x8008: return 2; case 0x800a: return 3; case 0x800b: return 4; } return 0;'
 for ty in ('struct Fl { u8 a, b; };','struct Fl { u16 a : 8; u16 b : 8; };'):
  for z in ('r.b = fl(d); r.a = fl(s);','u8 y = fl(d); r.b = y; u8 x = fl(s); r.a = x;'):
   for rt in ('u8','int'):
    W.append(h.replace('K','15')+ty+'\nstatic inline %s fl(int m) { %s }\nvoid f(Ts* p, int s, int d) { Fl r; %s *(Fl*)at(p, &p->m_122) = r; }\n// as ._Z1fP2Tsii 00b0055c\n'%(rt,F,z))
run('00afffd0',V,900); run('00b0055c',W,1100)
