#include "wkc2.h"
struct Nd_00a86a58 { Nd_00a86a58* m_0; Nd_00a86a58* m_4; int m_8; };
template<class T_00a86a58> static inline T_00a86a58* nxt(Nd_00a86a58* s) { Nd_00a86a58* n = s->m_4; if (n->m_8 < 0) return 0; return (T_00a86a58*)n; }
struct Vc_00a86a58 : Nd_00a86a58 { int m_12; struct Gp_00a86a58* m_16; char z20[34]; signed char m_54; char z55; short m_56[8]; }; struct Gp_00a86a58 { char z[12]; int m_12; char z16[8]; Nd_00a86a58 m_24; }; struct Cm_00a86a58 { int m_0, m_4, m_8; }; extern "C" { void fn_00a8e368(int, int, int, int); void fn_00a88434(int); }
void f_00a86a58(Gp_00a86a58* g, Cm_00a86a58* q) { int z = q->m_4; for (Vc_00a86a58* v = nxt<Vc_00a86a58>(&g->m_24); v; v = nxt<Vc_00a86a58>(v)) { for (int i = 0; i < v->m_54; i++) { if (v->m_56[i] >= 0) { fn_00a8e368(v->m_56[i], 2, 0, 0); if (z) { fn_00a88434(v->m_56[i]); v->m_56[i] = -1; } } } } }
// as ._Z10f_00a86a58P11Gp_00a86a58P11Cm_00a86a58 00a86a58
