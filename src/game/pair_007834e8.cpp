#include "wkc2.h"
struct WW; typedef int LT; 
#define IX(i) i
struct W { char z[404]; void* v; }; struct S;  struct S { char z0[686]; u16 a686; char z688[300]; u32 a988; char z992[112452]; u8 a113444; u8 a113445; };
 
extern "C" {
void fn_0004dfc8(WW*, void*, u32, int, bool); s64 fn_00048e64(WW*, int, u32);
static void __attribute__((noinline)) stub_00781368(S* p0, W* p1, u16 p2, int p3) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); } static void __attribute__((noinline)) stub_00783464(S* p0, W* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } static void __attribute__((noinline)) stub_00781488(S* p0, W* p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } static void __attribute__((noinline)) stub_00781594(S* p0, W* p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" void fn_007834e8(S* s, W* w) { LT v13; bool v26; u8 v43; u8 v44; u8 v45; void* v = w->v; WW* d = (WW*)w; for (v13 = (int)(0); v13 < s->a113444; v13++) { v26 = (bool)(s->a113445 == v13); fn_0004dfc8(d, v, (u32)(IX(v13) + fn_00048e64(d, 1904, 480)), 1, !v26); fn_0004dfc8(d, v, (u32)(IX(v13) + fn_00048e64(d, 1907, 480)), 1, v26); } if (s->a113445 != 0) { if (s->a113445 != 1) { if (s->a113445 != 2) { return; } v43 = (u8)(u8(s->a113445)); fn_0004dfc8(d, v, 1768, 1, 0); fn_0004dfc8(d, v, 1875, 1, 0); fn_0004dfc8(d, v, 1891, 1, 1); fn_0004dfc8(d, v, 1854, 1, 0); fn_0004dfc8(d, v, 1860, 1, 0); stub_00781368(s, w, u16(s->a686), 0); s->a988 = (u32)(v43); stub_00783464(s, w); return; } v44 = (u8)(u8(s->a113445)); fn_0004dfc8(d, v, 1768, 1, 0); fn_0004dfc8(d, v, 1875, 1, 1); fn_0004dfc8(d, v, 1891, 1, 0); fn_0004dfc8(d, v, 1854, 1, 1); fn_0004dfc8(d, v, 1860, 1, 1); stub_00781488(s, w, 0); s->a988 = (u32)(v44); return; } v45 = (u8)(u8(s->a113445)); fn_0004dfc8(d, v, 1768, 1, 1); fn_0004dfc8(d, v, 1875, 1, 0); fn_0004dfc8(d, v, 1891, 1, 0); fn_0004dfc8(d, v, 1854, 1, 0); fn_0004dfc8(d, v, 1860, 1, 0); stub_00781594(s, w, 0); s->a988 = (u32)(v45); }
}
