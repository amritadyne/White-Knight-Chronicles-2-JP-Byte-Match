#include "wkc2.h"
struct N { N* a; N* b; int c; }; struct S { N e[256]; N* f; char p[2052]; s16 n; };extern "C" { static void __attribute__((noinline)) stub_0097fe58(N* p0) { __asm__ volatile ("" : : "r"(p0)); } } 
extern "C" N* fn_0097fec0(S* s) { N* r = 0; s16 n = s->n; if (n < 256) { r = &s->e[n]; s->n = n + 1; } else if (s->f) { r = s->f; N* x = r->b; if (x) { x->a = 0; s->f = x; } stub_0097fe58(r); } return r; }
