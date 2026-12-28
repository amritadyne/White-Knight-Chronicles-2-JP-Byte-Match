#include "wkc2.h"
template <class T_> struct Vw_ : T_ {}; template <class T_> static inline Vw_<T_>* vw_(T_* p) { return (Vw_<T_>*)p; }
struct Rg { u16 a, b; }; struct Ts { union { struct { char z[12]; Rg e4[4]; Rg e[25]; } ; struct { char y[102]; u16 m_102; char x2[18]; u16 m_122; char x[8]; int m_132; }; }; }; extern "C" { extern u16 g_0141c66a_[]; }
static inline char* at(Ts* p, u16* w) { u16 k = *w; u32 i = k; if (k > 15) { int q = vw_(p)->m_132++; Rg g = { 5, g_0141c66a_[5] }; p->e[q] = g; *w = q;  i = (u16)q; } return (char*)p + p->e[i].b; }
union Fl { u8 w; struct { u8 z : 4, a : 1, b : 1, c : 1, d : 1; }; };
void f(Ts* p, u32 a) { Fl r; r.b = a >> 8; r.c = a >> 16; r.d = a >> 24; *(u8*)at(p, &p->m_102) = r.w; r.a = a; }
// as ._Z1fP2Tsj 00afffd0
