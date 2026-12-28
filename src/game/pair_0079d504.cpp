#include "wkc2.h"
struct D { char p[404]; u32 w; }; struct D1 : D { }; struct X { u32 z; void* v; }; extern "C" { void fn_0004e14c(D*, u32, u32, int, s16*, s16*); void fn_0004e4d4(D*, u32, u32, s16, s16); void fn_000506a0(D*, u32, u32, s16, s16, float, int); } struct S { char p[122]; s16 k; char p1[228]; u32 id; char q[96084]; s16 x, y; }; extern "C" static void __attribute__((noinline)) stub_0079c44c(S* p0, D1* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

extern "C" void fn_0079d504(S* s, D1* d, int m) { u32 w = d->w; u32 t[3] = { 2550, 2562, 2568 }; fn_0004e14c(d, w, t[s->k], 0, &s->x, &s->y); s->x -= 40; s->y -= 40; if (m == 0) fn_0004e4d4(d, w, s->id, s->x, s->y); else fn_000506a0(d, w, s->id, s->x, s->y, 0.15f, 8); stub_0079c44c(s, d); }
