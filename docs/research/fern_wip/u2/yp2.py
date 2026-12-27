from alt import *
pre='#include "wkc2.h"\nstruct Rg { u16 a, b; }; struct Ts { union { struct { char z[12]; Rg e4[4]; Rg e[25]; } ; struct { char y[102]; u16 m_102; char x2[18]; u16 m_122; char x[8]; int m_132; }; }; }; extern "C" { extern u16 g_0141c66a_[]; }\n'
B='u16 i = *w; if (i > 15) { int q = p->m_132++; Rg g = { K, g_0141c66a_[K] }; p->e[q] = g; *w = q; i = q; } return (char*)p + p->e[i].b;'
h=pre+'static inline void* at(Ts* p, u16* w) { %s }\n'%B
W=[];V=[]
F='switch (m) { case 0x8007: return 1; case 0x8008: return 2; case 0x800a: return 3; case 0x800b: return 4; } return 0;'
TY=[('struct Fl { u32 z : 16, a : 8, b : 8; };','Fl r = {0}; ','r.a','r.b','*(u32*)&r','u16'),
('struct Fl { u8 z0, z1, a, b; };','Fl r = {0}; ','r.a','r.b','*(u32*)&r','u16'),
('union Fl { u32 w; struct { u32 z : 16, a : 8, b : 8; }; };','Fl r; r.w = 0; ','r.a','r.b','r.w','u16'),
('union Fl { u32 w; struct { u8 z0, z1, a, b; }; };','Fl r; r.w = 0; ','r.a','r.b','r.w','u16'),
('union Fl { u16 w; struct { u8 a, b; }; };','Fl r; r.w = 0; ','r.a','r.b','r.w','u16'),
('struct Fl { u16 a : 8, b : 8; };','Fl r = {0}; ','r.a','r.b','r','Fl'),
('struct Fl { u8 a, b; };','Fl r = {0}; ','r.a','r.b','r','Fl'),
]
for ty,d0,a,b,w,wt in TY:
 for rt in ('u8','int','u32'):
  W.append(h.replace('K','15')+ty+'\nstatic inline %s fl(int m) { %s }\nvoid f(Ts* p, int s, int d) { %s%s = fl(d); %s = fl(s); *(%s*)at(p, &p->m_122) = %s; }\n// as ._Z1fP2Tsii 00b0055c\n'%(rt,F,d0,b,a,wt,w))
for ty,d0,w,wt in (('struct Fl { u32 z : 28, a : 1, b : 1, c : 1, d : 1; };','Fl r = {0};','*(u32*)&r','u8'),('union Fl { u32 w; struct { u32 z : 28, a : 1, b : 1, c : 1, d : 1; }; };','Fl r; r.w = 0;','r.w','u8'),('union Fl { u8 w; struct { u8 z : 4, a : 1, b : 1, c : 1, d : 1; }; };','Fl r; r.w = 0;','r.w','u8'),('struct Fl { u8 z : 4, a : 1, b : 1, c : 1, d : 1; };','Fl r = {0};','r','Fl')):
  for o in ('r.d = a >> 24; r.c = a >> 16; r.b = a >> 8; r.a = a;','r.a = a; r.b = a >> 8; r.c = a >> 16; r.d = a >> 24;','r.d = a >> 24 & 1; r.c = a >> 16 & 1; r.b = a >> 8 & 1; r.a = a & 1;','r.b = a >> 8; r.c = a >> 16; r.d = a >> 24; r.a = a;'):
   V.append(h.replace('K','5')+ty+'\nvoid f(Ts* p, u32 a) { %s %s *(%s*)at(p, &p->m_102) = %s; }\n// as ._Z1fP2Tsj 00afffd0\n'%(d0,o,wt,w))
run('00afffd0',V,700); run('00b0055c',W,1100)
