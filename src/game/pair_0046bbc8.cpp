#include "wkc2.h"
struct E { char p[12]; int v; char q[12]; }; struct S { char z[4]; E* e; }; extern "C" static u16 __attribute__((noinline)) stub_0046bb34(S* p0) { u16 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" int fn_0046bbc8(S* s, int k) { E* e = s->e; int n = stub_0046bb34(s); for (u16 i = 0; ({ u32 y_ = n; y_; }) != i; i++, e++) if (e->v == k) return i; return 0; }
}
