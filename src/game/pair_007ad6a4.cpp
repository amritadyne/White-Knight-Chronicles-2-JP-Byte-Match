#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_007ad4c8(void* p0, void* p1, u64 p2, int p3, void* p4, void* p5) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4), "r"(p5)); } } struct S { char p[1284]; u8 a, b, c, d; };
extern "C" void fn_007ad6a4(S* s, void* x, u64 y) { if (s->a || s->b) stub_007ad4c8(s, x, y, 2329, &s->a, &s->b); else if (s->c || s->d) stub_007ad4c8(s, x, y, 2231, &s->c, &s->d); }
