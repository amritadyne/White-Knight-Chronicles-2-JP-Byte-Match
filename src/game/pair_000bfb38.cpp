#include "wkc2.h"
#include "wkc2.h"
struct N { N* n; char z[34]; u16 a, b; }; struct S { char z[36]; N* h; int c; };
extern "C" { static void __attribute__((noinline)) stub_000bfa98(N* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" u8 fn_000bfb38(S* s, u16 a, u16 b) { u8 r = 0; N* p = 0; N* n = s->h; while (n) { if (n->a == a && n->b == b) { N* q = n; n = n->n; if (p) p->n = n; else s->h = n; stub_000bfa98(q); s->c--; r = 1; } else { p = n; n = n->n; } } return r; }
