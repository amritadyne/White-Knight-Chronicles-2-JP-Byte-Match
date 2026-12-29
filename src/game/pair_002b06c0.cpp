#include "wkc2.h"
struct M; struct N { char p[272]; u8 b272, b273; }; struct V; extern "C" void fn_002b8078(V*); extern "C" void fn_002b8c88(V*); struct Vh { V* p; void go() { if (p) { fn_002b8078(p); fn_002b8c88(p); } } }; struct S { char p[52]; Vh k52; char q[98936]; u32 k98992; char r[54532]; N n; }; struct GG { M* k0; char p[244]; float f248; }; extern GG g_014e17c0; extern u32 g_014173cc; struct K;
extern "C" { int fn_00035700(u32); void fn_00035734(u32, void**, u32*); K* fn_0054186c(); void fn_005438ec(K*, void*, u32); void fn_00035ad4(u32); void fn_000c03cc(N*); void fn_000c09dc(N*, u16, u32, u32, u32, int); void fn_002b8078(V*); void fn_002b8c88(V*); u8 fn_002bdbf8(M*); }
extern "C" static void __attribute__((noinline)) stub_002afc38() { __asm__ volatile ("" : : ); }
extern "C" static void __attribute__((noinline)) stub_002afbfc() { __asm__ volatile ("" : : ); }
extern "C" static void __attribute__((noinline)) stub_002afbc4() { __asm__ volatile ("" : : ); }
extern "C" static void __attribute__((noinline)) stub_002afb8c() { __asm__ volatile ("" : : ); }
extern "C" static void __attribute__((noinline)) stub_002afb54() { __asm__ volatile ("" : : ); }
extern "C" static void __attribute__((noinline)) stub_002af758(u32* p0, float p1) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_002b0470(M* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" void fn_002b06c0(S* s) { if (g_014173cc != (u32)-1) { int r = fn_00035700(g_014173cc); if (r == 6) { void* a; u32 b; fn_00035734(g_014173cc, &a, &b); fn_005438ec(fn_0054186c(), a, b); fn_00035ad4(g_014173cc); g_014173cc = -1; } else if (r == -2) { fn_00035ad4(g_014173cc); g_014173cc = -1; } } stub_002afc38(); stub_002afbfc(); stub_002afbc4(); fn_000c03cc(&s->n); if (s->n.b272 && !s->n.b273 && fn_002bdbf8(g_014e17c0.k0)) { s->n.b273 = 1; fn_000c09dc(&s->n, 2, 214, 0, 0, 5); } s->k52.go(); stub_002afb8c(); stub_002afb54(); stub_002af758(&s->k98992, g_014e17c0.f248); stub_002b0470(g_014e17c0.k0); }
