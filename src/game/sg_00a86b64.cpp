#include "wkc2.h"
struct Nd_00a86b64 { Nd_00a86b64* m_0; Nd_00a86b64* m_4; int m_8; };
template<class T_00a86b64> static inline T_00a86b64* nxt(Nd_00a86b64* s) { Nd_00a86b64* n = s->m_4; if (n->m_8 < 0) return 0; return (T_00a86b64*)n; }
struct Vc_00a86b64 : Nd_00a86b64 { int m_12; struct Gp_00a86b64* m_16; char z20[34]; signed char m_54; char z55; short m_56[8]; }; struct Gp_00a86b64 { char z[12]; int m_12; char z16[8]; Nd_00a86b64 m_24; }; struct Cm_00a86b64 { int m_0, m_4, m_8; }; extern "C" { void fn_00a8e368(int, int, int, int); void fn_00a88434(int); }
void f_00a86b64(Gp_00a86b64* g, Cm_00a86b64* q) { int sh = q->m_0 == 6 ? 0 : 24; int k = q->m_4; int z = q->m_8; for (Vc_00a86b64* v = nxt<Vc_00a86b64>(&g->m_24); v; v = nxt<Vc_00a86b64>(v)) { if ((v->m_8 >> sh) == k) { for (int i = 0; i < v->m_54; i++) { if (v->m_56[i] >= 0) { fn_00a8e368(v->m_56[i], 2, 0, 0); if (z) { fn_00a88434(v->m_56[i]); v->m_56[i] = -1; } } } } } }
// as ._Z10f_00a86b64P11Gp_00a86b64P11Cm_00a86b64 00a86b64
