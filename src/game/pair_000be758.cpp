#include "wkc2.h"
#include "wkc2.h"
struct N { N* n; char z[4]; int k; }; struct L { char z[44]; N* h; N* t; u16 c; }; struct O { int z; L l; }; struct H;
extern "C" { static void __attribute__((noinline)) stub_000be3a8(H* p0, N* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" u8 fn_000be758(H* h, L* l, N* n, N* p) { if (p) p->n = n->n; else l->h = n->n; n->n = 0; if (l->t == n) l->t = p; l->c--; stub_000be3a8(h, n); return 1; }
