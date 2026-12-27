#include "wkc2.h"
extern "C" { static u8 __attribute__((noinline)) stub_0055e764(void* p0, int p1, int* p2, int* p3) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; } } struct S { char p[36]; int f[128]; int e[64]; };
extern "C" int fn_0055e8e0(S* s, int k) { int a, b; if (!stub_0055e764(s, k, &a, &b)) return 0; s->f[a * 8 + b] = 0; s->e[a * 8 + b] = 0; return 1; }
