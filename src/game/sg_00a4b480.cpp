#include "wkc2.h"
struct Ty_00a4b480; struct Ad_00a4b480 { u32 a, b, c; }; struct Cn_00a4b480 { u32 m_0; int z1; int m_8; int z2[14]; void* m_68; int z3[2]; void (*m_80)(void*, u16, const u8*, u32); void (*m_84)(void*, int); int z4[2]; void (*m_96)(void*, u16, Ad_00a4b480*, int); int z5[5]; Ty_00a4b480* m_120; int z6[2]; int (*m_132)(u32, void*); void (*m_136)(u32, int); int (*m_140)(u32, void*); int z7[2]; u32 (*m_152)(Ty_00a4b480*, int, u16, void*, int); int z8[3]; int (*m_168)(void*); };
extern "C" void fn_00a401d8(const u8*, u16*);
extern "C" void fn_00a402dc(const u8*, u32*);
extern "C" { static int __attribute__((noinline)) stub_00a49414(u32) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" void fn_00a40114(u8*, u8);
extern "C" void fn_00a401b4(u8*, u16);
extern "C" { static u32 __attribute__((noinline)) stub_00a4a400() { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00a4a448() { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static Cn_00a4b480* __attribute__((noinline)) stub_00a4957c(u32) { Cn_00a4b480* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
struct Ms_00a4b480 { const void* a; u32 b; u8* c; u32 d; int z[12]; u32 tot; u32 cnt; };
u32 f_00a4b480(u32 h, u32 s, u32 e, const void* q) { if (!q || !e || e <= s || e > 0xffff) return 2; u32 er = stub_00a4a400(); if (er) return er; u32 r = 2; Cn_00a4b480* c = stub_00a4957c(h); if (c) { r = 52013; if (c->m_8 == 8) { u8 b[3]; Ms_00a4b480 m; int n; u8 l = (e - s) / 8 + 1; if (s) { fn_00a40114(b, l | 128); fn_00a401b4(b + 1, s); n = 3; } else { fn_00a40114(b, l); n = 1; } m.a = q; m.b = l; m.c = b; m.d = n; m.tot = l; m.tot += n; m.cnt = 2; r = c->m_152(c->m_120, 57, 0xffff, &m, 64); } } stub_00a4a448(); return r; }
// as ._Z10f_00a4b480jjjPKv 00a4b480
