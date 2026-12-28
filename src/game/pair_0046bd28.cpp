#include "wkc2.h"
struct E { u16 z; u16 v; u32 y; int k; char p[16]; }; struct S { u32 z; E* e; }; extern "C" static u16 __attribute__((noinline)) stub_0046bb34(S* p0) { u16 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" int fn_0046bd28(S* s, int k) { E* e = s->e; int n = stub_0046bb34(s); for (u16 i = 0; i != n; i++) { if (e->k == k) return e->v; e++; } return 0; }
}
