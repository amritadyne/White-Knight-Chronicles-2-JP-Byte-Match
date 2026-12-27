#include "wkc2.h"
struct L { int a, b, c, d, e, f; void clr() { a = 0; b = 0; c = 0; d = 0; e = 0; f = 0; } }; struct N { int k; L l; }; struct S { char p[4256]; N* h; };extern "C" { static void __attribute__((noinline)) stub_0016c92c(void* p0, int p1, int p2, void* p3) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); } } 
extern "C" N* fn_0016cae0(S* s, int k) { N* n = s->h; if (!n) return 0; n->k = k; stub_0016c92c(s, 3, 0, n); n->l.clr(); return n; }
