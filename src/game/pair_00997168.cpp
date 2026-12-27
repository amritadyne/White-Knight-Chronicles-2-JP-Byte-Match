#include "wkc2.h"
struct V { int a, b, c, d, e; void z() { e = 0; a = 0; b = 0; c = 0; d = 0; } }; struct S { int a, b, c; V v; int d; u16 h1, h2; float f; int g, i, j, k; int y; int m, n; u16 h3; };extern "C" { static void __attribute__((noinline)) stub_00996c9c(S* p0) { __asm__ volatile ("" : : "r"(p0)); } } 
extern "C" void fn_00997168(S* s) { stub_00996c9c(s);
s->f = 0.0f; s->a = 0; s->b = 0; s->c = 0; s->h1 = 0; s->h2 = 0; s->d = 0; s->i = 0; s->g = 0; s->k = 0; s->j = 0; s->f = 0.0f; s->v.z(); s->n = 0; s->h3 = 0; s->m = 0; }
