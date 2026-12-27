#include "wkc2.h"
struct Vf_00a4ac80 { u32 (*m_0)(void*, int, u16, u8*, int, int); }; struct Cn_00a4ac80 { int z[2]; int m_8; int z1[13]; u8 m_64; char y1[43]; int m_108, m_112; int y2; void* m_120; int y3[5]; u32 (*m_144)(void*, int, u16, u8*, int, int); };
struct Cm_00a4ac80 { char z0[8]; int m_8; char z1[108]; void* m_120; char z2[16]; u32 (*m_140)(u32, u32); char z3[8]; u32 (*m_152)(void*, u32, u32, void*, u32); char z4[12]; u32 (*m_168)(void*, u32); u32 (*m_172)(void*, u32); u32 (*m_176)(void*, u32); };
extern "C" { static u32 __attribute__((noinline)) stub_00a4a400() { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00a4a448() { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static Cm_00a4ac80* __attribute__((noinline)) stub_00a4957c(u32) { Cm_00a4ac80* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" void fn_00a401b4(u8*, u16);
static inline bool ok(Cm_00a4ac80* c) { return c->m_120 != 0; }
u32 f_00a4ac80(u32 h, void* q) { u32 e = stub_00a4a400(); if (!e) { u32 r = 2; Cm_00a4ac80* c = stub_00a4957c(h); Cm_00a4ac80* d = c; if (c && q && d->m_120) r = d->m_176(c, (u32)q); stub_00a4a448(); e = r; } return (u32)e; }
// as ._Z10f_00a4ac80jPv 00a4ac80
