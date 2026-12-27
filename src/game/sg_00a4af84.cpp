#include "wkc2.h"
struct Vf_00a4af84 { u32 (*m_0)(void*, int, u16, u8*, int, int); }; struct Cn_00a4af84 { int z[2]; int m_8; int z1[13]; u8 m_64; char y1[43]; int m_108, m_112; int y2; void* m_120; int y3[5]; u32 (*m_144)(void*, int, u16, u8*, int, int); };
extern "C" { static u32 __attribute__((noinline)) stub_00a4a400() { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00a4a448() { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static Cn_00a4af84* __attribute__((noinline)) stub_00a4957c(u32) { Cn_00a4af84* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" void fn_00a401b4(u8*, u16);
extern "C" { static u32 __attribute__((noinline)) stub_00a4aed0(u32, u8) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
u32 f_00a4af84(u32 h, int on) { u32 e = stub_00a4a400(); if (e) return e; u32 r = 2; Cn_00a4af84* c = stub_00a4957c(h); if (c) { u8 m = c->m_64; if (on) { if (!(m & 1)) m |= 1; } else if (m & 1) m &= 0xfe; r = stub_00a4aed0(h, m); } stub_00a4a448(); return r; }
// as ._Z10f_00a4af84ji 00a4af84
