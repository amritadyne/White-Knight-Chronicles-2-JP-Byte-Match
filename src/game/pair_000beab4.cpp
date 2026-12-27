#include "wkc2.h"
#include "wkc2.h"
struct N { N* n; char z[4]; int k; }; struct L { char z[44]; N* h; N* t; u16 c; }; struct O { int z; L l; }; struct H;
extern "C" { static void __attribute__((noinline)) stub_000be3a8(H* p0, N* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" u8 fn_000beab4(H* h, O* o) { if (!o) return 0; L* l = (L*)((int)o + 4); N* n = l->h; while (n) { N* q = n; __typeof__(n->n) x_0 = n->n; n = x_0; q->n = 0; stub_000be3a8(h, q);} l->h = 0; l->t = 0; l->c = 0; return 1; }
