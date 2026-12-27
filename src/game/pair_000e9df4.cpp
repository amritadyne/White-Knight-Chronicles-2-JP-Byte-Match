#include "wkc2.h"
#include "wkc2.h"
struct S { int* p; int n; int z[3]; int m; };
extern "C" { static int __attribute__((noinline)) stub_000e9958(int* p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static int __attribute__((noinline)) stub_000e9858(int* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" { static void __attribute__((noinline)) stub_000e98e4(int* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" int fn_000e9df4(S* s, int* o, int wt) { if (!s) { *o = 0; return -1; } int r = -1; if (0 <= stub_000e9958(&s->m, 0)) { if (s->n == 0 && wt) stub_000e9858(&s->m, 0); if (s->n) { r = 0; *o = s->p[--s->n];} else r = -1; stub_000e98e4(&s->m); } return r; }
