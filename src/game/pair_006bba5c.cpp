#include "wkc2.h"
struct D { char p[404]; u32 w; }; struct D1 : D { }; struct XX_ { u32 z; void* v; }; struct X { u32 z; void* v; float f8, f12; }; struct S; extern "C" { extern const float g_011af93c; void fn_000c03cc(S*); void fn_00048d64(D*, int, float); void fn_0004fe94(D*, u32, u32, float); void fn_006a8a28(void*); int fn_0004633c(D*, X*); }
struct S { char f0[1000]; D1 d; char f1[3600]; int st; char f2[9100]; char ob[4]; char f3[133]; bool b1; char f4[214]; s16 h; u8 b2; char f5[1]; s16 h2; char f6[266]; u8 b3, b4; char f7[241]; u8 b5; char f8[6]; char n[64]; char f9[128]; u8 b6; char f10[10]; bool b7, b8; char f11[245]; float g0; char f12[4]; float g1; }; extern "C" static void __attribute__((noinline)) stub_006b17f4(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_006adab8(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_006ac7dc(S* p0, int p1, const char* p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" static u8 __attribute__((noinline)) stub_006adb20(S* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static u16 __attribute__((noinline)) stub_006abb68(S* p0) { u16 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" int fn_006bba5c(S* s, X* x) { fn_000c03cc(s); if (!s->b8) return 1; D1* d = &s->d; D* e = d; u32 w = d->w;
fn_00048d64(e, 3, -0.23f); fn_00048d64(e, 7, -0.23f); fn_00048d64(e, 5, -0.23f); fn_00048d64(e, 6, -0.23f); fn_00048d64(e, 0, -0.23f); fn_00048d64(e, 2, -0.23f); fn_00048d64(e, 1, -0.23f); fn_00048d64(e, 4, -0.23f);
if (s->h > 0) fn_0004fe94(e, w, 1329, 1.0f); else fn_0004fe94(e, w, 1329, 0.0f);
if (s->st != 2) return 1;
if (s->h2 > 1) s->b2 = 0; else s->h2++;
if (s->b1) stub_006b17f4(s);
fn_006a8a28(s->ob); fn_0004633c(e, x);
if (stub_006adb20(s)) { if (s->g1 >= g_011af93c) { s->g0 -= 1.5f; if (s->g0 < -50000.0f) s->g0 = 0; } else s->g1 += x->f12; } else { s->g1 = 0; s->g0 = 0; }
if (s->b5 && s->b6 && !s->b3) if (!s->b4) { stub_006ac7dc(s, 31912, s->n); s->b4 = 1; }
u16 k = stub_006abb68(s); if (!k) { if (s->b7) stub_006adab8(s); s->b7 = k; return 1; } s->b7 = 1; return 1; }
