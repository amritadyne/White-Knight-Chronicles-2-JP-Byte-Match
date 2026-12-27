#include "wkc2.h"
#include "wkc2.h"
typedef void* P;
struct Q { P* a; u32 n; int z[2]; u32 cap; u32 lk[4]; };
extern "C" { static int __attribute__((noinline)) stub_000e9958(void* p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static int __attribute__((noinline)) stub_000e98e4(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" { static int __attribute__((noinline)) stub_000e97e0(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" int fn_000e9d3c(Q* q, P v) { u32 r = -1; if (!q) return r; if (stub_000e9958(q->lk, 0) < 0) return r; u32 n = q->n; if (q->cap > n) { q->a[n] = v; q->n = n + 1; r = 0; stub_000e97e0(q->lk); } stub_000e98e4(q->lk); return r; }
