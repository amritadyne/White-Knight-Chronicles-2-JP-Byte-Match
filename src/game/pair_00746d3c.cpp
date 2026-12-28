#include "wkc2.h"
struct WW; typedef int LT; 
#define IX(i) i
struct W { char z[404]; void* v; }; struct S;  struct S { virtual void vf0(); virtual void vf1(); virtual void vf2(); virtual void vf3(); virtual void vf4(); virtual void vf5(); virtual void vf6(); virtual void vf7(); virtual void vf8(); virtual void vf9(); virtual void vf10(); virtual void vf11(); virtual int vf12(); virtual void vf13(); virtual void vf14(); virtual void* vf15(void); char z4[420]; u32 a424; char z428[3433]; u8 a3861; u8 a3862; };
 
extern "C" {
void fn_0004dfc8(WW*, void*, u32, int, bool); u32 fn_00048e64(WW*, int, u32);
static void __attribute__((noinline)) stub_00744d7c(S* p0, W* p1, u16 p2, int p3) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); } static void __attribute__((noinline)) stub_00746664(S* p0, W* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } static void __attribute__((noinline)) stub_00744ea8(S* p0, W* p1, u16 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } static void __attribute__((noinline)) stub_00746778(S* p0, W* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" void fn_00746d3c(S* s, W* w) { char* t6; char* t11; LT v13; bool v26; char v42; u8 v43; __typeof__(w->v) x_0 = w->v; void* v = x_0; WW* d = (WW*)w; for (v13 = (int)(0); v13 < s->a3861; v13++) { v26 = (bool)(v13 == s->a3862); fn_0004dfc8(d, v, (u32)(fn_00048e64(d, 752, 120) + IX(v13)), 1, !v26); fn_0004dfc8(d, v, (u32)(fn_00048e64(d, 725, 120) + IX(v13)), 1, v26); } if (0 != s->a3862) { if (s->a3862 != 1) { return; } v42 = (u8)(u8(s->a3862)); fn_0004dfc8(d, v, 1562, 1, 0); fn_0004dfc8(d, v, 893, 1, 1); s->a424 = (u32)(v42); t6 = (char*)(s->vf15()); stub_00744d7c(s, w, u16(FIELD(u16, t6, 2)), 0); stub_00746664(s, w); return; } v43 = (u8)(u8(s->a3862)); fn_0004dfc8(d, v, 1562, 1, 1); fn_0004dfc8(d, v, 893, 1, 0); s->a424 = (u32)(v43); t11 = (char*)(s->vf15()); stub_00744ea8(s, w, u16(FIELD(u16, t11, 2))); stub_00746778(s, w);}
}
