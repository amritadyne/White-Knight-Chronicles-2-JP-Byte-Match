#include "wkc2.h"
struct Cn_00a4a61c { u32 m_0; int z; int m_8; int z1[13]; u8 m_64; int y0[13]; void* m_120; int y3[5]; u32 (*m_144)(void*, int, u16, u8*, int, int); };
extern "C" { static u32 __attribute__((noinline)) stub_00a4a400() { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00a4a448() { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static Cn_00a4a61c* __attribute__((noinline)) stub_00a4957c(u32) { Cn_00a4a61c* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" void fn_00a401b4(u8*, u16);
static inline u32 ck() { return stub_00a4a400(); }
static inline u32 im(u32 h, u16 v, u8 w) { u32 e = stub_00a4a400(); if (e) return e; u32 r = 2; Cn_00a4a61c* c = stub_00a4957c(h); if (c) { u8 b[3]; b[0] = w; fn_00a401b4(b + 1, v); r = c->m_144(c->m_120, 47, 0xffff, b, 3, 64); } stub_00a4a448(); return r; }
static inline u32 i2(u32 h, u16 v, u8 w) { u32 r = stub_00a4a400(); if (r == 0) { r = 2; Cn_00a4a61c* c = stub_00a4957c(h); if (c) { u8 b[3]; b[0] = w; fn_00a401b4(b + 1, v); r = c->m_144(c->m_120, 47, 0xffff, b, 3, 64); } stub_00a4a448(); } return r; }
u32 f_00a4a61c(u32 h, u16 v, u32 w) { u32 q = 52000; if (w - 1 <= 2) { u32 e = ck(); q = e; if (e == 0) { u32 r = 2; Cn_00a4a61c* c = stub_00a4957c(h); if (c) { u8 b[3]; b[0] = w; fn_00a401b4(b + 1, v); r = c->m_144(c->m_120, 47, 0xffff, b, 3, 64); } stub_00a4a448(); q = r; } } return q; }
// as ._Z10f_00a4a61cjtj 00a4a61c
