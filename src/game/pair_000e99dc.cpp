#include "wkc2.h"
#include "wkc2.h"
typedef void* P;
struct Q { Q() {} u32 a; int n; u32 rd; int z[2]; u32 sz; u32 lk[4]; };
extern "C" { static int __attribute__((noinline)) stub_000e9958(void* p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static int __attribute__((noinline)) stub_000e98e4(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" int fn_000e99dc(Q* q, u32* a, int* n) { if (0 > stub_000e9958(q->lk, 0)) { *n = 0; *a = 0; return -1;} int k = q->n; if (0 != k && a) *a = q->a + q->rd * q->sz; *n = k; stub_000e98e4(q->lk); return 0; }
