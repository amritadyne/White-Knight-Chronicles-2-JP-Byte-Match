#include "wkc2.h"
#include "wkc2.h"
struct S { char z[124]; int k; char z1[4880]; char n[64]; }; extern "C" { void fn_00078b9c(char*); int fn_01057e48(char*); }
extern "C" { static void __attribute__((noinline)) stub_00127ca4(S* p0, int p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } }
extern "C" int fn_00129da0(S* s, char** o) { if (s->k) { stub_00127ca4(s, 0, 4205); return -1; } if (!s->n[0]) { int r = fn_01057e48(s->n); if (r) return r; } fn_00078b9c(s->n); *o = s->n; return 0; }
