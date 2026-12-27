#include "wkc2.h"
struct Vf { u32 (*m_0)(void*, int, u16, u8*, int, int); }; struct Cn { int z[2]; int m_8; int z1[13]; u8 m_64; char y1[43]; int m_108, m_112; int y2; void* m_120; int y3[5]; u32 (*m_144)(void*, int, u16, u8*, int, int); };
struct Cm { char z0[8]; int m_8; char z1[108]; void* m_120; char z2[16]; u32 (*m_140)(u32, u32); char z3[8]; u32 (*m_152)(void*, u32, u32, void*, u32); char z4[12]; u32 (*m_168)(void*, u32); u32 (*m_172)(void*, u32); u32 (*m_176)(void*, u32); };
extern "C" { static u32 __attribute__((noinline)) stub_00a4a400() { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00a4a448() { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static Cm* __attribute__((noinline)) stub_00a4957c(u32) { Cm* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" void fn_00a401b4(u8*, u16);
extern "C" void fn_00a40114(u8*, u8);
struct Ms { u32 z[16]; u32 tot; };
static inline u32 op(u32 b, int t) { return t ? b + 48 : b; } static inline u32 fg(int t) { return t ? 48 : 0; }
u32 f(u32 h, u32 w, u32 q, Ms* m, int t) { if (!m || m->tot > 1400) return 2; u32 e = stub_00a4a400(); if (!e) { u32 r = 2; Cm* c = stub_00a4957c(h); if (c) { r = 52013; if (c->m_8 == 8) { u32 x = c->m_168(c, q); u32 k; k = op(2, t); if (w != 65534) { k = 11; if (w != 65535) k = op(3, t); } r = c->m_152((void*)x, k, w, m, q); } } stub_00a4a448(); e = r; } return (u32)e; }
// as ._Z1fjjjP2Msi 00a4bd8c
