#include "wkc2.h"
#include "wkc2.h"
struct N { int z; u16 k; u16 z1; N* nx; }; struct L { N* a; N* b; u16 k, n; };
extern "C" { static int __attribute__((noinline)) stub_0030fde0(N* p0, N* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" int fn_0031001c(N* h, L* l) { if (h == 0) return 0; u16 k = l->k; int n = 0; N* q; N* p = h; do { q = p; n++; q->k = k; p = q->nx;} while (p); if (l->a) { stub_0030fde0(l->b, h); l->b = q; l->n += n; } else { l->a = h; l->b = q; l->n = n;} return 1; }
