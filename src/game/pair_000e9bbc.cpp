#include "wkc2.h"
extern "C" { static int __attribute__((noinline)) stub_000e9958(void* a0, int a1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_000e97e0(void* a0) { __asm__ volatile ("" : : "r"(a0)); } }
extern "C" { static void __attribute__((noinline)) stub_000e98e4(void* a0) { __asm__ volatile ("" : : "r"(a0)); } }
extern "C" { static int __attribute__((noinline)) stub_000e9858(void* a0, int a1) { __asm__ volatile ("" : : "r"(a0), "r"(a1)); } }
struct M { int a; }; struct S { char* b; u32 cnt, rd, wr, cap, sz; M m; };
extern "C" void* fn_00bc2ee0(void*, const void*, u32); static inline int go(S* s, void* e, int wt, M* m) { if (s->cnt <= 0) { if (!wt) return -1; stub_000e9858(m, 0); if (s->cnt == 0) return -1; } if (e) fn_00bc2ee0(e, s->b + s->sz * s->rd, s->sz); s->cnt--; s->rd = (s->rd + 1) % s->cap;  stub_000e97e0(m); return 0; }
extern "C" int fn_000e9bbc(S* s, void* e, int wt) { M* m = &s->m; if (stub_000e9958(m, 0) < 0) return -1; s64 r = go(s, e, wt, m); stub_000e98e4(m); return r; }
