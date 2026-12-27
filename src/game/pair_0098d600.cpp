#include "wkc2.h"
#include "wkc2.h"
struct P5 { P5() {} int a, b, c, d, e, f, g; s16 h, i; int j, k; u8 l; }; struct A5 { A5() {} int z; int k; };
extern "C" int __attribute__((noinline)) stub_0098afc8(void* s, P5 p) { int r; asm volatile("" : "=r"(r) : "r"(s), "r"(&p)); return r; }
extern "C" int fn_0098d600(void* s, A5* a, int, u64 n) { u32 x_0; P5 p; if (!a) return 0; p.a = 0; p.b = 0; p.c = 0; p.e = a->k; p.d = 0; p.f = 0; p.g = 0; p.h = 0; p.i = n; p.k = 0; p.j = 24; p.l = 0; x_0 = stub_0098afc8(s, p); if (x_0 > 0) return 1; return 0;}
