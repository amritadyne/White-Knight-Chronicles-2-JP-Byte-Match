#include "wkc2.h"
struct Vf { u32 (*m_0)(void*, int, u16, u8*, int, int); }; struct Cn { int z[2]; int m_8; int z1[13]; u8 m_64; char y1[43]; int m_108, m_112; int y2; void* m_120; int y3[5]; u32 (*m_144)(void*, int, u16, u8*, int, int); };
static void* __attribute__((noinline)) stub_00a4a400() { void* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void __attribute__((noinline)) stub_00a4a448() { __asm__ volatile ("" : : : "memory"); }
static Cn* __attribute__((noinline)) stub_00a4957c(u32) { Cn* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(u32 h, u32 m) { u32 e = (u32)stub_00a4a400(); if (e) return e; u32 r = 2; if (!(m & 0xf0)) { Cn* c = stub_00a4957c(h); if (c) { u8 b = m; c->m_64 = m; r = c->m_144(c->m_120, 13, 0xffff, &b, 1, 64); } } stub_00a4a448(); return r; }
// as ._Z1fjj 00a4aed0
