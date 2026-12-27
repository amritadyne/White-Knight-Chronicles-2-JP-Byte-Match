#include "wkc2.h"
struct Nd_00a840bc { Nd_00a840bc* m_0; Nd_00a840bc* m_4; int m_8; };
static inline Nd_00a840bc* nx(Nd_00a840bc* s) { Nd_00a840bc* n = s->m_4; if (n->m_8 < 0) n = 0; return n; }
struct Tk_00a840bc : Nd_00a840bc { int z; }; struct Gg_00a840bc { char z[24]; Nd_00a840bc m_24; };
extern "C" { static void __attribute__((noinline)) stub_00a83f98(Tk_00a840bc*) { __asm__ volatile ("" : : : "memory"); } }
void f_00a840bc(Gg_00a840bc* g, int k, int h) { Tk_00a840bc* n; for (Tk_00a840bc* t = (Tk_00a840bc*)nx(&g->m_24); t; t = n) { n = (Tk_00a840bc*)nx(t); if ((t->m_8 >> h) == k) stub_00a83f98(t); } }
// as ._Z10f_00a840bcP11Gg_00a840bcii 00a840bc
