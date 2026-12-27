#include "wkc2.h"
struct Rg { u16 a, b; }; struct Ts { union { struct { char z[12]; Rg e4[4]; Rg e[25]; } ; struct { char y[102]; u16 m_102; char x2[18]; u16 m_122; char x[8]; int m_132; }; }; }; extern "C" { extern u16 g_0141c66a_[]; }
static inline void* at(Ts* p, u16* w) { u16 i = *w; if (i > 15) { int q = p->m_132++; Rg g = { 5, g_0141c66a_[5] }; p->e[q] = g; *w = q; i = q; } return (char*)p + p->e[i].b; }
union Bf { struct { u8 z : 4, a : 1, b : 1, c : 1, d : 1; }; u8 w; };
void f(Ts* p, u32 a) { Bf v; v.z = 0; v.a = a; v.b = a >> 8; v.c = a >> 16; v.d = a >> 24; *(Bf*)at(p, &p->m_102) = v; }
// as ._Z1fP2Tsj 00afffd0
