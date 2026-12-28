#include "wkc2.h"
extern "C" static void __attribute__((noinline)) stub_0061d6f0(void* p0, int p1, u32 p2, int p3, short p4, short p5, int p6, int p7) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4), "r"(p5), "r"(p6), "r"(p7)); }
struct S { char p[1202]; short k; char q[600]; int a; };
extern "C" {
extern "C" void fn_0061e480(S* s, int a) { for (int i = 0; i < 3; i++) stub_0061d6f0(s, a, (u32)(s->a), 0, i, (s->k + i) % 3, 0, 0); }
}
