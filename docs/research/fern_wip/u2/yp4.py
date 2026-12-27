from alt import *
pre='#include "wkc2.h"\nstruct Rg { u16 a, b; }; struct Ts { union { struct { char z[12]; Rg e4[4]; Rg e[25]; } ; struct { char y[102]; u16 m_102; char x2[18]; u16 m_122; char x[8]; int m_132; }; }; }; extern "C" { extern u16 g_0141c66a_[]; }\n'
AL='int q = p->m_132++; Rg g = { K, g_0141c66a_[K] }; p->e[q] = g; *w = q; '
B='u16 k = *w; u32 i = k; if (k > 15) { %s i = (u16)q; } return %s;'
RT=['(char*)((u32)p + p->e[i].b)','(char*)p + (int)p->e[i].b','&((char*)p)[p->e[i].b]','(char*)p + (u32)p->e[i].b','(char*)(p->e[i].b + (u32)p)']
F='switch (m) { case 0x8007: return 1; case 0x8008: return 2; case 0x800a: return 3; case 0x800b: return 4; } return 0;'
UU='union Fl { u16 w; struct { u8 a, b; }; };'
W=[]
def mk(r,ty,rt,body): W.append(pre+'static inline char* at(Ts* p, u16* w) { %s }\n'.replace('%s',B%(AL,RT[r])).replace('K','15')+ty+'\nstatic inline %s fl(int m) { %s }\nvoid f(Ts* p, int s, int d) { %s }\n// as ._Z1fP2Tsii 00b0055c\n'%(rt,F,body))
for r in range(5): mk(r,UU,'u8','Fl r; r.w = 0; r.b = fl(d); r.a = fl(s); *(u16*)at(p, &p->m_122) = r.w;')
SE='u32 v = 0; v = (v & ~0xff) | (fl(d) & 0xff); v = (v & ~0xff00) | (fl(s) & 0xff) << 8; '
for rt in ('u8','u32'):
 for b in ('Fl r = {0}; r.b = fl(d); r.a = fl(s); *(u16*)at(p, &p->m_122) = r.w;','Fl r; r.b = fl(d); r.a = fl(s); *(u16*)at(p, &p->m_122) = r.w;','Fl r; r.w = 0; r.b = fl(d); r.a = fl(s); *(Fl*)at(p, &p->m_122) = r;','Fl r; r.w = 0; r.b = fl(d); r.a = fl(s); ((Fl*)at(p, &p->m_122))->w = r.w;'):
  for ty in (UU,'union Fl { u32 w; struct { u8 z0, z1, a, b; }; };','union Fl { u32 w; struct { u32 z : 16, a : 8, b : 8; }; };','union Fl { u16 w; struct { u16 a : 8, b : 8; }; };'):
   mk(0,ty,rt,b)
print(len(W)); run('00b0055c',W,1100)
import pickle
