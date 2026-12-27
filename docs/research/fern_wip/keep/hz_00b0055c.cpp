#include "wkc2.h"
struct Rg { u16 a, b; }; struct Ts { union { struct { char z[12]; Rg e4[4]; Rg e[25]; } ; struct { char y[102]; u16 m_102; char x2[18]; u16 m_122; char x[8]; int m_132; }; }; }; extern "C" { extern Rg g_0141c66a_[]; }
static inline char* at(Ts* p, u16* w) { u16 k = *w; u32 i = k; if (k > 15) { int q = p->m_132++; Rg g = { 15, g_0141c66a_[7].b }; p->e[q] = g; *w = q;  i = (u16)q; } int o = p->e[i].b; return (char*)p + o; }
union Fl { u16 w; struct { u8 a, b; }; };
static inline u8 fl(int m) { switch (m) { case 0x8007: return 1; case 0x8008: return 2; case 0x800a: return 3; case 0x800b: return 4; } return 0; }
void f(Ts* p, int s, int d) { Fl r; r.b = fl(d); r.a = fl(s); *(u16*)at(p, &p->m_122) = r.w; }
// as ._Z1fP2Tsii 00b0055c
