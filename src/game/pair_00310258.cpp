#include "wkc2.h"
struct N { int p; u16 k; u16 y; N* n; }; struct S { N* h; N* t; u16 z, n; };extern "C" { static void __attribute__((noinline)) stub_0030fde0(void* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } } 
extern "C" N* fn_00310258(S* s) { N* n = s->h; if (n) { s->n--; if (n == s->t) { s->h = 0; s->t = 0; s->n = 0; } else s->h = n->n; n->p = 0; n->k = 0; stub_0030fde0(n, 0); } return n; }
