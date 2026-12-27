#include "wkc2.h"
struct WW; typedef int LT; 
#define IX(i) i
struct W { char z[404]; void* v; }; struct S;  struct S { char z0[694]; u16 a694; char z696[300]; u32 a996; char z1000[112452]; u8 a113452; u8 a113453; char z113454[91626]; u32 a205080; };
 
extern "C" {
void fn_0004dfc8(WW*, void*, u32, int, bool); u32 fn_00048e64(WW*, int, u32);
static void __attribute__((noinline)) stub_007a1b7c(S* p0, W* p1, u16 p2, int p3) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); } static void __attribute__((noinline)) stub_007a3224(S* p0, W* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } static void __attribute__((noinline)) stub_007a1c9c(S* p0, W* p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } static void __attribute__((noinline)) stub_007a1da8(S* p0, W* p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" void fn_007a5190(S* s, W* w) { LT v13; bool v26; u8 v43; u8 v44; u8 v45; void* v = w->v; WW* d = (WW*)w; for (v13 = 0; v13 < s->a113452; v13++) { v26 = v13 == s->a113453; fn_0004dfc8(d, v, fn_00048e64(d, 1904, s->a205080) + IX(v13), 1, !v26); fn_0004dfc8(d, v, fn_00048e64(d, 1907, s->a205080) + IX(v13), 1, v26); } if (s->a113453 != 0) { if (s->a113453 != 1) { if (s->a113453 != 2) { return; } v43 = u8(s->a113453); fn_0004dfc8(d, v, 1768, 1, 0); fn_0004dfc8(d, v, 1875, 1, 0); fn_0004dfc8(d, v, 1891, 1, 1); fn_0004dfc8(d, v, 1854, 1, 0); fn_0004dfc8(d, v, 1860, 1, 0); stub_007a1b7c(s, w, u16(s->a694), 0); s->a996 = v43; stub_007a3224(s, w); return; } v44 = u8(s->a113453); fn_0004dfc8(d, v, 1768, 1, 0); fn_0004dfc8(d, v, 1875, 1, 1); fn_0004dfc8(d, v, 1891, 1, 0); fn_0004dfc8(d, v, 1854, 1, 1); fn_0004dfc8(d, v, 1860, 1, 1); stub_007a1c9c(s, w, 0); s->a996 = v44; return; } v45 = u8(s->a113453); fn_0004dfc8(d, v, 1768, 1, 1); fn_0004dfc8(d, v, 1875, 1, 0); fn_0004dfc8(d, v, 1891, 1, 0); fn_0004dfc8(d, v, 1854, 1, 0); fn_0004dfc8(d, v, 1860, 1, 0); stub_007a1da8(s, w, 0); s->a996 = v45; }
}
