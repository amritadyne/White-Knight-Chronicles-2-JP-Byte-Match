#include "wkc2.h"
struct E { u32 z[2]; int id; u32 y[4]; }; struct S { u32 z; E* e; }; extern "C" static u16 __attribute__((noinline)) stub_0046bb34(S* p0) { u16 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" int fn_0046bc3c(S* s, int k) { E* e = s->e; u16 n = stub_0046bb34(s); for (u16 i = 0; i != n; i++, e++) if (e->id == k) return i; return 0; }
}
