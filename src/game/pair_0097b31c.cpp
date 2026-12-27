#include "wkc2.h"
struct P { int n; u32 k; int z; struct { void** q; int y; } e[1]; };extern "C" { static void __attribute__((noinline)) stub_0097ae54(void* p0) { __asm__ volatile ("" : : "r"(p0)); } } 
extern "C" int fn_0097b31c(P* p) { if (!p) return 0; int n = p->n; void** q = p->e[p->k >> 1].q; for (int i = 0; i != n; i++) stub_0097ae54(q[i]); return 1; }
