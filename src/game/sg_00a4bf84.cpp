#include "wkc2.h"
struct Gz_00a4bf84 { char z[144]; u32 m_144; }; extern "C" { extern Gz_00a4bf84 g_015348e4_; }
struct Cn_00a4bf84 { u32 m_0; int z; int m_8; int z1[13]; u8 m_64; void* m_68; void (*m_72)(void*, int, void*, u32, int); int y1[6]; void* m_100; int y2[3]; u32 m_116; void* m_120; int y3[4]; u32 (*m_140)(u32, void*); u32 (*m_144)(void*, int, u16, u8*, int, int); };
extern "C" { static u32 __attribute__((noinline)) stub_00a4a400() { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00a4a448() { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static Cn_00a4bf84* __attribute__((noinline)) stub_00a4957c(u32) { Cn_00a4bf84* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" void fn_00a401b4(u8*, u16);
extern "C" { static int __attribute__((noinline)) stub_00a49414(u32) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
u32 f_00a4bf84(void* x) { u32 e = stub_00a4a400(); if (e) return e; u32 r = 0; for (u32 i = 0; i < g_015348e4_.m_144 && r == 0; i++) { r = 0; if (stub_00a49414(i)) { Cn_00a4bf84* c = stub_00a4957c(i); if (c) { r = 3; if (c->m_140) r = c->m_140(i, x); } } } stub_00a4a448(); return r; }
// as ._Z10f_00a4bf84Pv 00a4bf84
