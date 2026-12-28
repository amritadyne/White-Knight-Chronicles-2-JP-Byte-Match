#include "wkc2.h"
struct WW; typedef int LT; 
#define IX(i) i
struct W { char z[404]; void* v; }; struct S;  struct S { char z0[382]; u16 a382; char z384[300]; u32 a684; char z688[112140]; u8 a112828; u8 a112829; };
 
extern "C" {
void fn_0004dfc8(WW*, void*, u32, int, bool); s64 fn_00048e64(WW*, int, u32);
static void __attribute__((noinline)) stub_0074bfb4(S* p0, W* p1, u16 p2, int p3) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); } static void __attribute__((noinline)) stub_0074df70(S* p0, W* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } static void __attribute__((noinline)) stub_0074c0d4(S* p0, W* p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } static void __attribute__((noinline)) stub_0074c1e0(S* p0, W* p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" void fn_0074dff4(S* s, W* w) { LT v13; bool v26; u8 v43; u8 v44; u8 v45; void* v = w->v; WW* d = (WW*)w; for (v13 = (int)(0); v13 < s->a112828; v13++) { v26 = (bool)(s->a112829 == v13); fn_0004dfc8(d, v, (u32)(IX(v13) + fn_00048e64(d, 1445, 130)), 1, !v26); fn_0004dfc8(d, v, (u32)(IX(v13) + fn_00048e64(d, 1448, 130)), 1, v26); } if (s->a112829 != 0) { if (s->a112829 != 1) { if (s->a112829 != 2) { return; } v43 = (u8)(u8(s->a112829)); fn_0004dfc8(d, v, 765, 1, 0); fn_0004dfc8(d, v, 872, 1, 0); fn_0004dfc8(d, v, 862, 1, 1); fn_0004dfc8(d, v, 1452, 1, 0); fn_0004dfc8(d, v, 1458, 1, 0); stub_0074bfb4(s, w, u16(s->a382), 0); s->a684 = (u32)(v43); stub_0074df70(s, w); return; } v44 = (u8)(u8(s->a112829)); fn_0004dfc8(d, v, 765, 1, 0); fn_0004dfc8(d, v, 872, 1, 1); fn_0004dfc8(d, v, 862, 1, 0); fn_0004dfc8(d, v, 1452, 1, 1); fn_0004dfc8(d, v, 1458, 1, 1); stub_0074c0d4(s, w, 0); s->a684 = (u32)(v44); return; } v45 = (u8)(u8(s->a112829)); fn_0004dfc8(d, v, 765, 1, 1); fn_0004dfc8(d, v, 872, 1, 0); fn_0004dfc8(d, v, 862, 1, 0); fn_0004dfc8(d, v, 1452, 1, 0); fn_0004dfc8(d, v, 1458, 1, 0); stub_0074c1e0(s, w, 0); s->a684 = (u32)(v45); }
}
