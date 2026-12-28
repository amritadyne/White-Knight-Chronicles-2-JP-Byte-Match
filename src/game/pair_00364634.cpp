#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S; struct unk_00364634_gm17f4; struct unk_00364634_gm1794; struct unk_00364634_gm17f4_0; struct S { char z0[8]; void* a8; u32 a12; };
struct unk_00364634_gm17f4 { unk_00364634_gm17f4_0* f_0; }; struct unk_00364634_gm1794 { u8 f_0; }; struct unk_00364634_gm17f4_0 { u32 f_0; }; extern unk_00364634_gm17f4 g_00364634_0; extern unk_00364634_gm1794 g_00364634_1;
extern "C" {
int fn_0037c9a4(void*); int fn_004b4e98(u32); int fn_00073750(); void fn_004b4ef8(u32, int); void fn_002e8d08(u32); void fn_004b50b0(u32);
extern "C" static void __attribute__((noinline)) stub_003645a0(S* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" void fn_00364634(S* s) { int t1; int t2; u32 v1; if (s->a8 != 0) { fn_0037c9a4(s->a8); } v1 = u32(g_00364634_0.f_0->f_0); t1 = fn_004b4e98(s->a12); if (t1 != 0) { t2 = fn_00073750(); if (t2 != 1 || int(g_00364634_1.f_0) == 0) { stub_003645a0(s, 0); return; } } fn_004b4ef8(s->a12, 1); fn_002e8d08(v1); fn_004b50b0(s->a12); }
}
