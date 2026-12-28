#include "wkc2.h"
struct D { char p[404]; u32 w; }; struct D1 : D { }; struct T6 { u32 a[5]; }; struct S { char p[124]; int st; }; extern "C" static void __attribute__((noinline)) stub_008f45a0(S* p0, D1* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" static void __attribute__((noinline)) stub_008f47b0(S* p0, D1* p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" { extern const u32 g_011bb748[]; u8 fn_00bc8150(D*, u32, int); void fn_00bc8110(D*, u32, u32, int, int); }
extern "C" int fn_008f4a00(S* s, void*, D1* d) { if (d == 0) return 1; u32 w = d->w; if (s->st == 1) { s->st = 2; stub_008f47b0(s, d, 1); return 4; } if (s->st == 2 && !fn_00bc8150(d, w, 4)) { s->st = 1; T6 t; t.a[0] = g_011bb748[3]; t.a[1] = g_011bb748[4]; t.a[2] = g_011bb748[5]; t.a[3] = g_011bb748[6]; t.a[4] = g_011bb748[7]; for (u32* p = t.a; *p; p++) fn_00bc8110(d, w, *p, 1, 0); stub_008f45a0(s, d); fn_00bc8110(d, w, 6, 1, 1); return 5; } return 4; }
