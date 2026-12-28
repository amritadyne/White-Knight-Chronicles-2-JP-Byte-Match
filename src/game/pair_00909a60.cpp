#include "wkc2.h"
struct D { char p[404]; u32 w; }; struct D1 : D { }; struct O { char p[10208]; int k208; char q[8]; bool b10220; }; struct X { u32 z; void* v; }; struct S { char p[36]; O* o; char q[76]; int k116; char q1[12]; int k132; u32 f136; bool b140, b141; };
extern "C" static void __attribute__((noinline)) stub_00908bc4(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_00908a10(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static u8 __attribute__((noinline)) stub_009089d0(S* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" { void fn_00bc89b0(D*, u32, u32, int, int); void fn_00bc8110(D*, u32, u32, int, int); void fn_00bc86d0(D*, u32, u32, int, int); void fn_008ffb78(O*, int); void fn_008fbb68(O*, int, void*); void fn_00bc8680(D*, u32, u32, float); void fn_00bc95c0(D*, u32, u32); void fn_00bc86e0(D*, u32, u32, float, float, float, int); void fn_008fb924(O*); }
extern "C" int fn_00909a60(S* s, void*, D1* d, X* y) { if (d == 0) return 0; u32 w = d->w; s->k116 = 0; stub_00908bc4(s); s->k132 = 0; s->b141 = 0; fn_00bc89b0(d, w, 122, 101, 103); fn_00bc8110(d, w, 122, 1, 1); fn_00bc86d0(d, w, 13, 0, 1); fn_00bc8110(d, w, 380, 1, 0); fn_008ffb78(s->o, 1); stub_00908a10(s); s->o->k208 = -1; fn_008fbb68(s->o, 10, y->v);
if (!s->b140) fn_00bc8680(d, w, 122, 0.0f); if (stub_009089d0(s)) { fn_00bc95c0(d, w, 12); fn_00bc8680(d, w, 12, 0.0f); } s->o->b10220 = 0; if (s->f136 & 8) fn_008fb924(s->o); fn_00bc86e0(d, w, 357, 1.0f, 0.3f, 1.0f, 4); return 2; }
