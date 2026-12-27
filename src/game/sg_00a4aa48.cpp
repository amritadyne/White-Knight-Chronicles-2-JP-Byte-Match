#include "wkc2.h"
struct Ty_00a4aa48; struct Ad_00a4aa48 { u32 a, b, c; }; struct Cn_00a4aa48 { u32 m_0; int z1; int m_8; int z2[14]; void* m_68; int z3[2]; void (*m_80)(void*, u16, const u8*, u32); void (*m_84)(void*, int); int z4[2]; void (*m_96)(void*, u16, Ad_00a4aa48*, int); int z5[5]; Ty_00a4aa48* m_120; int z6[2]; int (*m_132)(u32, void*); void (*m_136)(u32, int); int (*m_140)(u32, void*); int z7[2]; u32 (*m_152)(Ty_00a4aa48*, int, u16, void*, int); int z8[3]; int (*m_168)(void*); };
extern "C" void fn_00a401d8(const u8*, u16*);
extern "C" void fn_00a402dc(const u8*, u32*);
extern "C" { static int __attribute__((noinline)) stub_00a49414(u32) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" void fn_00a40114(u8*, u8);
extern "C" void fn_00a401b4(u8*, u16);
extern "C" { static u32 __attribute__((noinline)) stub_00a4a400() { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00a4a448() { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static Cn_00a4aa48* __attribute__((noinline)) stub_00a4957c(u32) { Cn_00a4aa48* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
struct Ms_00a4aa48 { const void* a; u32 b; u8* c; u32 d; int z[12]; u32 tot; u32 cnt; };
struct Rq_00a4aa48 { u8 m_0; char z[6]; u8 m_7; char y[3]; u8 m_11; char x[3]; u8 m_15; u16 m_16; const void* m_20; };
u32 f_00a4aa48(u32 h, const Rq_00a4aa48* p) { u32 e = stub_00a4a400(); if (e) return e; u32 r = 2; Cn_00a4aa48* c = stub_00a4957c(h); if (c) { u8 b[6]; Ms_00a4aa48 m; fn_00a40114(b, p->m_0); fn_00a40114(b + 1, p->m_7); fn_00a40114(b + 2, p->m_11); fn_00a40114(b + 3, p->m_15); fn_00a401b4(b + 4, p->m_16); m.a = p->m_20; m.b = p->m_16; m.c = b; m.d = 6; m.tot = p->m_16 + 6; m.cnt = 2; r = c->m_152(c->m_120, 49, 0xffff, &m, 64); } stub_00a4a448(); return r; }
// as ._Z10f_00a4aa48jPK11Rq_00a4aa48 00a4aa48
