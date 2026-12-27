#include "wkc2.h"
struct Nd { Nd* m_0; Nd* m_4; int m_8; };
template<class T> static inline T* nxt(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) return 0; return (T*)n; }
struct Vc : Nd { int m_12; struct Gp* m_16; char z20[34]; signed char m_54; char z55; short m_56[8]; }; struct Gp { char z[12]; int m_12; char z16[8]; Nd m_24; }; struct Cm { int m_0, m_4, m_8; }; extern "C" { void fn_00a8e368(int, int, int, int); void fn_00a88434(int); }
void f(Gp* g, Cm* q) { int sh = q->m_0 == 6 ? 0 : 24; int k = q->m_4; int z = q->m_8; for (Vc* v = nxt<Vc>(&g->m_24); v; v = nxt<Vc>(v)) { if ((v->m_8 >> sh) == k) { for (int i = 0; i < v->m_54; i++) { if (v->m_56[i] >= 0) { fn_00a8e368(v->m_56[i], 2, 0, 0); if (z) { fn_00a88434(v->m_56[i]); v->m_56[i] = -1; } } } } } }
// as ._Z1fP2GpP2Cm 00a86b64
