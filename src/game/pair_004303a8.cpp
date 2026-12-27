#include "wkc2.h"
#include "wkc2.h"
struct E { E() {} u32 k; float a, b; }; struct S { S() {} int z[10]; E* e; u16 z1; int n; };
extern "C" { static u32 __attribute__((noinline)) stub_0042ee38(S* p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" int fn_004303a8(S* s) { u32 k; k = stub_0042ee38(s); for (int i = 0; i != s->n; i++) { E* e = (s->e + i); int x_1 = e->k; __typeof__(e->k) x_2 = e->k; __typeof__(x_2) x_0 = x_1; if (x_0 == k) { __typeof__(e->b) x_3 = e->b; if (e->a != 0) return 1; bool r = 0 == x_3; return !r;}} return 0;}
