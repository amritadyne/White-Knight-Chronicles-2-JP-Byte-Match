from alt import *
pre='#include "wkc2.h"\nstruct Rg { u16 a, b; }; struct Ts { union { struct { char z[12]; Rg e4[4]; Rg e[25]; } ; struct { char y[102]; u16 m_102; char x2[18]; u16 m_122; char x[8]; int m_132; }; }; }; extern "C" { extern u16 g_0141c66a_[]; }\n'
AL='int q = p->m_132++; Rg g = { K, g_0141c66a_[K] }; p->e[q] = g; *w = q; '
IN=['u16 i = *w; if (i > 15) { %s i = q; } return (char*)p + p->e[i].b;','u16 k = *w; u32 i = k; if (k > 15) { %s i = (u16)q; } return (char*)p + p->e[i].b;','u16 k = *w; int i = k; if (k > 15) { %s i = (u16)q; } return (char*)p + p->e[i].b;','u16 k = *w; u16 i = k; if (k > 15) { %s i = q; } return (char*)p + p->e[i].b;','if (*w > 15) { %s } return (char*)p + p->e[*w].b;']
AN='static inline u16 al(Ts* p, u16* w, u16 k) { if (k > 15) { %s k = q; } return k; }\n'%AL
AN2='static inline u16 al(Ts* p, u16* w) { u16 k = *w; if (k > 15) { %s return q; } return k; }\n'%AL
AN3='static inline int al(Ts* p, u16* w) { u16 k = *w; if (k <= 15) return k; %s return (u16)q; }\n'%AL
H=[pre+'static inline char* at(Ts* p, u16* w) { %s }\n'%(x%AL) for x in IN]
H+=[pre+AN+'static inline char* at(Ts* p, u16* w) { u16 i = al(p, w, *w); return (char*)p + p->e[i].b; }\n']
H+=[pre+a+'static inline char* at(Ts* p, u16* w) { %s i = al(p, w); return (char*)p + p->e[i].b; }\n'%t for a in (AN2,AN3) for t in ('u16','int')]
F='switch (m) { case 0x8007: return 1; case 0x8008: return 2; case 0x800a: return 3; case 0x800b: return 4; } return 0;'
V=[];W=[]
for h in H:
 for z in ('Fl r; r.w = 0; r.b = fl(d); r.a = fl(s);','Fl r; r.w = 0; r.b = fl(d); r.a = fl(s); u16 v = r.w;'):
  W.append(h.replace('K','15')+'union Fl { u16 w; struct { u8 a, b; }; };\nstatic inline u8 fl(int m) { %s }\nvoid f(Ts* p, int s, int d) { %s *(u16*)at(p, &p->m_122) = %s; }\n// as ._Z1fP2Tsii 00b0055c\n'%(F,z,'v' if ' v ' in z else 'r.w'))
 for z in ('u32 v = 0; v |= (a >> 8 & 1) << 2; v |= (a >> 16 & 1) << 1; v |= (a >> 24 & 1); u32 k = (a & 1) << 3;','u8 v = (a >> 8 & 1) << 2 | (a >> 16 & 1) << 1 | (a >> 24 & 1); u8 k = (a & 1) << 3;'):
  V.append(h.replace('K','5')+'\nvoid f(Ts* p, u32 a) { %s u8* o = (u8*)at(p, &p->m_102); *o = k | v; }\n// as ._Z1fP2Tsj 00afffd0\n'%z)
run('00afffd0',V,700); run('00b0055c',W,1100)
