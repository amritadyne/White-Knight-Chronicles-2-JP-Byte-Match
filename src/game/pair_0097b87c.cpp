#include "wkc2.h"
struct P { int z; u32 k; int n; struct { void** q; int y; } e[1]; };extern "C" { static void __attribute__((noinline)) stub_0097b5ac(void* p0) { __asm__ volatile ("" : : "r"(p0)); } } 
extern "C" int fn_0097b87c(P* p) { if (!p) return 0; int n = p->n; void** q = p->e[p->k >> 1].q; for (int i = 0; i != n; i++, q++) stub_0097b5ac(*q); return 1; }
