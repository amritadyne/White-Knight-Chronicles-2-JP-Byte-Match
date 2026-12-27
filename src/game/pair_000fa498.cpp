#include "wkc2.h"
#include "wkc2.h"
struct S { S() {} char z[774576]; int m; };
extern "C" { static int __attribute__((noinline)) stub_000fa25c(int p0, int p1, int p2, u16 p3, u32 p4, u16 p5) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4), "r"(p5)); return r; } }
extern "C" void fn_000fa498(S* s, u32 a, u16 b) { if (!a) return; if (b <= 0) return; if (0 == s->m) { int k = stub_000fa25c(0, 0, 0, 0, a, b); k = stub_000fa25c(0, 0, 1, k, a, b); stub_000fa25c(0, 1, 0, k, a, b); return; } if (s->m == 1) { stub_000fa25c(1, 1, 0, 0, a, b); return; } stub_000fa25c(1, 0, 1, 0, a, b); }
