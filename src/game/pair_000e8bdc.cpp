#include "wkc2.h"
struct S { char p[24]; u32 x; char q[256]; int r; u64 a, b; char w[120]; u32 c, d; }; extern "C" { extern const char g_000e8bdc_1[]; void fn_000e95d4(S*); void fn_00017f2c(); void fn_00017f68(); void fn_00bc4a20(const char*, const char*, void*); } extern "C" static void __attribute__((noinline)) stub_000e776c(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static int __attribute__((noinline)) stub_000e8b6c(void* p0, int p1, int p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
static const u32 padc_000e8bdc[12] = {1, 2, 3, 4}; extern "C" const void* stub_padc_000e8bdc() { return padc_000e8bdc; }  static const char nm[] = "EnableEs";
extern "C" {
extern "C" int fn_000e8bdc(S* s, int k, u64 a, u64 b, u32 c, u32 d) {  stub_000e776c(&s->x); s->b = b; s->a = a; s->c = c; s->d = d; fn_000e95d4(s); fn_00017f2c(); int r = stub_000e8b6c(&s->x, 32, 1); fn_00017f68(); if (r < 0) { fn_00bc4a20(g_000e8bdc_1, nm, &s->x); return r; } s->r = r; return 0;  }
}
