#include "wkc2.h"
struct Vf { u32 (*m_0)(void*, int, u16, u8*, int, int); }; struct Cn { int z[2]; int m_8; int z1[13]; u8 m_64; char y1[43]; int m_108, m_112; int y2; void* m_120; int y3[5]; u32 (*m_144)(void*, int, u16, u8*, int, int); };
static u32 __attribute__((noinline)) stub_00a4a400() { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void __attribute__((noinline)) stub_00a4a448() { __asm__ volatile ("" : : : "memory"); }
static Cn* __attribute__((noinline)) stub_00a4957c(u32) { Cn* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
extern "C" void fn_00a401b4(u8*, u16);
u32 f(u32 h, u32 v, u32 w) { u32 e = stub_00a4a400(); if (e) return e; u32 r = 2; Cn* c = stub_00a4957c(h); if (c) { u8 b[3]; b[0] = w; fn_00a401b4(b + 1, v); r = c->m_144(c->m_120, 39, 0xffff, b, 3, 64); } stub_00a4a448(); return r; }
// as ._Z1fjjj 00a4a958
