#include "wkc2.h"
struct Nd { Nd* m_0; Nd* m_4; int m_8; };
static inline Nd* nx(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) n = 0; return n; }
struct Tk : Nd { int z; }; struct Gg { char z[24]; Nd m_24; };
static void __attribute__((noinline)) stub_00a83f98(Tk*) { __asm__ volatile ("" : : : "memory"); }
void f(Gg* g, int k, int h) { Tk* n; for (Tk* t = (Tk*)nx(&g->m_24); t; t = n) { n = (Tk*)nx(t); if ((t->m_8 >> h) == k) stub_00a83f98(t); } }
// as ._Z1fP2Ggii 00a840bc
