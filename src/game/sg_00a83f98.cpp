#include "wkc2.h"
struct Ln_00a83f98 { Ln_00a83f98* n; Ln_00a83f98* p; };
static inline void rm(Ln_00a83f98* e) { Ln_00a83f98* n = e->n; if (e != n) { n->p = e->p; e->p->n = n; e->p = e; e->n = e; } }
static inline void ad(Ln_00a83f98* h, Ln_00a83f98* e) { Ln_00a83f98* n = h->n; e->p = h; e->n = n; n->p = e; e->p->n = e; }
struct Po_00a83f98 : Ln_00a83f98 { int m_8, m_12; int z0; char m_20[32]; s16 m_52; s8 m_54; char z55; s16 m_56[1]; }; struct Gp_00a83f98 { char z[44]; Ln_00a83f98 m_44; }; Gp_00a83f98 g_01534c14_ = {{1}};
extern "C" { static void __attribute__((noinline)) stub_00a83570(void*) { __asm__ volatile ("" : : : "memory"); } void fn_00a8e368(int, int, int, int); void fn_00a88434(int); void fn_00a94c20(int); }
void f_00a83f98(Po_00a83f98* p) { stub_00a83570(p->m_20); for (int i = 0; i < p->m_54; i++) { if (p->m_56[i] >= 0) { fn_00a8e368(p->m_56[i], 3, 0, 0); fn_00a88434(p->m_56[i]); } } if (p->m_52 >= 0) fn_00a94c20(p->m_52); p->m_12 = 0; rm(p); ad(&g_01534c14_.m_44, p); }
// as ._Z10f_00a83f98P11Po_00a83f98 00a83f98
