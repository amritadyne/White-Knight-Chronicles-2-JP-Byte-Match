extern "C" void stub_any();
#include "wkc2.h"
static inline void CK(bool b) { if (!b) __asm__ volatile ("tw 31,1,1"); }
struct G_00b3f2ac { u32 a, b, c, d; int x[4]; u32 l, n; };
void f_00b3f2ac(G_00b3f2ac* g, u32 n) { CK(g->l && g->n >= n); g->d = n + g->d; if (g->c == g->d) g->d = g->a; g->l = 0; g->n = 0; }
// as ._Z10f_00b3f2acP10G_00b3f2acj 00b3f2ac
