#include "wkc2.h"
union V { vector float v; u16 h[8]; }; struct M { V a; union { u8 b; u32 w; }; }; struct S { char p[851548]; u8 f; }; extern "C" { void fn_001437ec(bool); } extern "C" static int __attribute__((noinline)) stub_000f9420(S* p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static u8 __attribute__((noinline)) stub_000faf54(S* p0, M* p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static void __attribute__((noinline)) stub_000fdb9c(S* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" int fn_000ff054(S* s) {  int r = stub_000f9420(s, 30); if (!r) { M m; m.w = r; m.a.v = (vector float){0,0,0,0}; m.a.h[3] = r; m.b = 30; if (stub_000faf54(s, &m)) { s->f = 0; fn_001437ec((void*)(s)); stub_000fdb9c(s); return 1; } } return 0;  }
}
