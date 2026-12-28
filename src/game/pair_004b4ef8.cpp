#include "wkc2.h"
struct S { u32 z; u32 h; u8 b; char p[11]; u32 a; char q[12]; u32 c; char r[20]; u32 d, e; }; struct L { u64 z[473]; }; extern "C" { extern S* g_004b4ef8_0; extern char g_004b4ef8_1[]; extern u8 g_004b4ef8_2; int fn_00035700(u32); void fn_00035734(u32, u32*, int*); void fn_000430e4(L*); void fn_00041c84(L*, void*); void fn_00042dd8(L*, u32, int); void fn_00042d9c(L*); } extern "C" static void __attribute__((noinline)) stub_004b4e4c(S* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" void fn_004b4ef8(S* s, int k) { if (s->h == -1) return; if (fn_00035700(s->h) != 6) return; u32 a = 0; int b = 0; fn_00035734(s->h, &a, &b); s->b = 0; s->a = 0; s->c = 0; s->d = 0; s->e = 0; g_004b4ef8_0 = s; L l; fn_000430e4(&l); fn_00041c84(&l, g_004b4ef8_1); fn_00042dd8(&l, a, b); g_004b4ef8_2 = 0; fn_00042d9c(&l); g_004b4ef8_0 = 0; g_004b4ef8_2 = 1; if (k) stub_004b4e4c(s); }
}
