#include "wkc2.h"
#include "wkc2.h"
struct N { N* n; char z[4]; int k; }; struct L { char z[44]; N* h; N* t; u16 c; }; struct O { int z; L l; }; struct H;
extern "C" { static u8 __attribute__((noinline)) stub_000be758(H* p0, L* p1, N* p2, N* p3) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; } }
struct D { int z; int k; };
extern "C" D* fn_000be93c(H* h, O* o, int k, int m, u8 del) { if (!o) return 0; L* l = (L*)((u32)o + 4); N* p = 0; int i = 0; for (N* n = l->h; n; p = n, n = n->n) { D* d = (D*)((u32)n + 4); if (d->k == k) { if (m == i) { if (del) stub_000be758(h, l, n, p); return d; } i++; } } return 0; }
