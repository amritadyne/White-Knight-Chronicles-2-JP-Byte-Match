#include "wkc2.h"
struct Ln { Ln* n; Ln* p; };
static inline void rm(Ln* e) { Ln* n = e->n; if (e != n) { n->p = e->p; e->p->n = n; e->p = e; e->n = e; } }
static inline void ad(Ln* h, Ln* e) { Ln* n = h->n; e->p = h; e->n = n; n->p = e; e->p->n = e; }
struct Po : Ln { int m_8, m_12; int z0; char m_20[32]; s16 m_52; s8 m_54; char z55; s16 m_56[1]; }; struct Gp { char z[44]; Ln m_44; }; Gp g_01534c14_ = {{1}};
extern "C" { void fn_00a83570(void*); void fn_00a8e368(int, int, int, int); void fn_00a88434(int); void fn_00a94c20(int); }
void f(Po* p) { fn_00a83570(p->m_20); for (int i = 0; i < p->m_54; i++) { if (p->m_56[i] >= 0) { fn_00a8e368(p->m_56[i], 3, 0, 0); fn_00a88434(p->m_56[i]); } } if (p->m_52 >= 0) fn_00a94c20(p->m_52); p->m_12 = 0; rm(p); ad(&g_01534c14_.m_44, p); }
// as ._Z1fP2Po 00a83f98
