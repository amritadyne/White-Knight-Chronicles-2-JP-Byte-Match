#include "wkc2.h"
extern "C" { static u32 __attribute__((noinline)) stub_00571254(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } struct E { u32 v; int z[6]; }; struct Q { char p[17976]; E e[8]; }; struct S { Q* q; };
extern "C" int fn_00577274(S* s) { Q* q = s->q; u32 n = stub_00571254(s); u32 m = 0; int r = -1; for (u32 i = 0; i < n; i++) { u32 v = q->e[i].v; if (m < v) { m = v; r = i; } } return r; }
