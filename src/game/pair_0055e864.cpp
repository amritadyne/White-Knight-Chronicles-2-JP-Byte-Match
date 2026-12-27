#include "wkc2.h"
extern "C" { static u8 __attribute__((noinline)) stub_0055e764(void* p0, int p1, int* p2, int* p3) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; } } struct E { int v; }; struct R { E c[8]; }; struct S { char p[548]; union { E e[64]; R r[8]; }; };
extern "C" int fn_0055e864(S* s, int k, int v) { int a, b; if (!stub_0055e764(s, k, &a, &b)) return 0; s->e[a * 8 + b].v = v; return 1; }
