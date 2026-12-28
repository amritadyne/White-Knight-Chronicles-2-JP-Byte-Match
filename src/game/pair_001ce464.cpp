#include "wkc2.h"
struct E { u32 z; int k; char p[40]; int v; u32 y; }; struct S { char p[1940]; E* e; u16 n; }; extern "C" static int __attribute__((noinline)) stub_001ce240(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" u32 fn_001ce464(S* s, void* a) { int k = stub_001ce240(a); E* e = s->e; u16 n = s->n; for (u16 i = 0; i != n; i++) { if (e->k == k) return e->v; e++; } return -1; }
}
