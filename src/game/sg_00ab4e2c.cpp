#include "wkc2.h"
struct Mm_00ab4e2c { const char* n; long long a, b; int c, d; };
extern "C" { static int __attribute__((noinline)) stub_00ab4d58(int, Mm_00ab4e2c*, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
int f_00ab4e2c(int p, long long a, long long b, int c) { Mm_00ab4e2c m; m.n = ""; m.a = a; m.b = b; m.c = c; m.d = 0; return stub_00ab4d58(p, &m, 1); }
// as ._Z10f_00ab4e2cixxi 00ab4e2c
