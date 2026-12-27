#include "wkc2.h"
#include "wkc2.h"
struct S { S() {} signed char z[10]; u16 m; char z1[4]; u32* b; u16 z2; u16 n; u16* a; };
extern "C" { static s16 __attribute__((noinline)) stub_003e463c(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" s16 fn_003e4730(S* s, int f) { if (s->n >= s->m) return -1; int k = stub_003e463c(s); if (k < 0) return -1; if (f == 0) { s->a[s->n] = k; s->b[k >> 5] |= 1 << ((k & 31) ^ 31); s->n++; } return k;}
