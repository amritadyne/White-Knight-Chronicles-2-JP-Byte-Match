#include "wkc2.h"
struct Ad { u32 a, b, c; }; struct Cn { u32 m_0; int z1; int m_8; int z2[14]; void* m_68; int z3[2]; void (*m_80)(void*, u16, const u8*, u32); void (*m_84)(void*, int); int z4[2]; void (*m_96)(void*, u16, Ad*, int); int z5[5]; void* m_120; int z6[2]; int (*m_132)(u32, void*); void (*m_136)(u32, int); int (*m_140)(u32, void*); int z7[2]; u32 (*m_152)(void*, int, u16, void*, int); int z8[3]; int (*m_168)(void*); };
extern "C" void fn_00a401d8(const u8*, u16*);
extern "C" void fn_00a402dc(const u8*, u32*);
static int __attribute__((noinline)) stub_00a49414(u32) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
extern "C" void fn_00a40114(u8*, u8);
extern "C" void fn_00a401b4(u8*, u16);
static u32 __attribute__((noinline)) stub_00a4a400() { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void __attribute__((noinline)) stub_00a4a448() { __asm__ volatile ("" : : : "memory"); }
static Cn* __attribute__((noinline)) stub_00a4957c(u32) { Cn* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
struct Mv { u32 v; u32 l; void* p; u32 pl; }; struct Ms { void* a; u32 b; void* c; u32 d; int z[12]; u32 tot; u32 cnt; };
u32 f(u32 h, u32 x, u8 l, void* q, u32 w) { if (w - 4 > 2) return 52000; u32 e = stub_00a4a400(); if (e) return e; u32 r = 2; Cn* c = stub_00a4957c(h); if (c) { r = 52013; if (c->m_8 == 8) { u8 b[4]; Ms m; u32 n; fn_00a40114(b, w); if (x) { fn_00a40114(b + 1, l | 128); fn_00a401b4(b + 2, x); n = 4; } else { fn_00a40114(b + 1, l); n = 2; } m.a = q; m.c = b; m.tot = l + n; m.cnt = 2; m.b = l; m.d = n; r = c->m_152(c->m_120, 47, 0xffff, &m, 64); } } stub_00a4a448(); return r; }
// as ._Z1fjjhPvj 00a4a478
