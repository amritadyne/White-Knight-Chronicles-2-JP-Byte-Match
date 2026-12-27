#include "wkc2.h"
struct Nd { Nd* m_0; Nd* m_4; int m_8; };
template<class T> static inline T* nxt(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) return 0; return (T*)n; }
struct Vc : Nd { int m_12; struct Gp* m_16; char z20[34]; signed char m_54; char z55; short m_56[8]; }; struct Gp { char z[12]; int m_12; char z16[8]; Nd m_24; }; struct Cm { int m_0, m_4, m_8; }; extern "C" { void fn_00a8e368(int, int, int, int); void fn_00a88434(int); }
void f(int a, Vc* v, int c) { for (int i = 0; i < v->m_54; i++) { short* x = &v->m_56[i]; if (*x >= 0) { if (c || *x != a) fn_00a8e368(*x, 3, 0, 0); fn_00a88434(*x); *x = -1; } } Gp* g = v->m_16; for (Vc* w = nxt<Vc>(&g->m_24); w; w = nxt<Vc>(w)) { if (w != v && w->m_8 == v->m_8) { for (int i = 0; i < w->m_54; i++) { if (w->m_56[i] >= 0) { fn_00a8e368(w->m_56[i], 3, 0, 0); fn_00a88434(w->m_56[i]); w->m_56[i] = -1; } } } } }
// as ._Z1fiP2Vci 00a85fa8
