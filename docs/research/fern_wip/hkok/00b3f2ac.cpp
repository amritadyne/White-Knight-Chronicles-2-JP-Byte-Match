extern "C" void stub_any();
#include "wkc2.h"
static inline void CK(bool b) { if (!b) __asm__ volatile ("tw 31,1,1"); }
struct G { u32 a, b, c, d; int x[4]; u32 l, n; };
void f(G* g, u32 n) { CK(g->l && g->n >= n); g->d = n + g->d; if (g->c == g->d) g->d = g->a; g->l = 0; g->n = 0; }
// as ._Z1fP1Gj 00b3f2ac
