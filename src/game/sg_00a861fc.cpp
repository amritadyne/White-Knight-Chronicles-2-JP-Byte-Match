#include "wkc2.h"
struct Nd_00a861fc { Nd_00a861fc* m_0; Nd_00a861fc* m_4; int m_8; };
template<class T_00a861fc> static inline T_00a861fc* nxt(Nd_00a861fc* s) { Nd_00a861fc* n = s->m_4; if (n->m_8 < 0) return 0; return (T_00a861fc*)n; }
struct Vc_00a861fc : Nd_00a861fc { int m_12; struct Gp_00a861fc* m_16; char z20[34]; signed char m_54; char z55; short m_56[8]; }; struct Gp_00a861fc { char z[12]; int m_12; char z16[8]; Nd_00a861fc m_24; }; struct Cm_00a861fc { int m_0, m_4, m_8; }; extern "C" { void fn_00a8e368(int, int, int, int); void fn_00a88434(int); }
void f_00a861fc(Gp_00a861fc* g, Cm_00a861fc* q) { int z = q->m_4; int n = z ? g->m_12 | 4 : g->m_12 & ~4; if (g->m_12 != n) { g->m_12 = n; for (Vc_00a861fc* v = nxt<Vc_00a861fc>(&g->m_24); v; v = nxt<Vc_00a861fc>(v)) { for (int i = 0; i < v->m_54; i++) { if (v->m_56[i] >= 0) { fn_00a8e368(v->m_56[i], 6, z, 0); } } } } }
// as ._Z10f_00a861fcP11Gp_00a861fcP11Cm_00a861fc 00a861fc
