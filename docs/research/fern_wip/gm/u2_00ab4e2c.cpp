#include "wkc2.h"
struct Mm { const char* n; long long a, b; int c, d; };
static int __attribute__((noinline)) stub_00ab4d58(int, Mm*, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
int f(int p, long long a, long long b, int c) { Mm m; m.n = ""; m.a = a; m.b = b; m.c = c; m.d = 0; return stub_00ab4d58(p, &m, 1); }
// as ._Z1fixxi 00ab4e2c
