#include "wkc2.h"
struct Vf_00a4b624 { u32 (*m_0)(void*, int, u16, u8*, int, int); }; struct Cn_00a4b624 { int z[2]; int m_8; int z1[13]; u8 m_64; char y1[43]; int m_108, m_112; int y2; void* m_120; int y3[5]; u32 (*m_144)(void*, int, u16, u8*, int, int); };
extern "C" { static u32 __attribute__((noinline)) stub_00a4a400() { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00a4a448() { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static Cn_00a4b624* __attribute__((noinline)) stub_00a4957c(u32) { Cn_00a4b624* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" void fn_00a401b4(u8*, u16);
u32 f_00a4b624(u32 h, u32 v) { u32 e = stub_00a4a400(); if (e) return e; u32 r = 2; if (v <= 0xffff) { Cn_00a4b624* c = stub_00a4957c(h); if (c) { r = 52013; if (c->m_8 == 8) { u8 b[2]; fn_00a401b4(b, v); r = c->m_144(c->m_120, 55, 0xffff, b, 2, 64); } } } stub_00a4a448(); return r; }
// as ._Z10f_00a4b624jj 00a4b624
