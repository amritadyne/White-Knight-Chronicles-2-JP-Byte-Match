#include "wkc2.h"
struct Vf_00a4b058 { u32 (*m_0)(void*, int, u16, u8*, int, int); }; struct Cn_00a4b058 { int z[2]; int m_8; int z1[13]; u8 m_64; char y1[43]; int m_108, m_112; int y2; void* m_120; int y3[5]; u32 (*m_144)(void*, int, u16, u8*, int, int); };
extern "C" { static u32 __attribute__((noinline)) stub_00a4a400() { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00a4a448() { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static Cn_00a4b058* __attribute__((noinline)) stub_00a4957c(u32) { Cn_00a4b058* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
u32 f_00a4b058(u32 h, int* o) { u32 e = stub_00a4a400(); if (e) return e; u32 r = 2; Cn_00a4b058* c = stub_00a4957c(h); if (c) { if (c->m_8 == 8) { r = 0; o[0] = c->m_108; o[1] = c->m_112; } else r = 52013; } stub_00a4a448(); return r; }
// as ._Z10f_00a4b058jPi 00a4b058
