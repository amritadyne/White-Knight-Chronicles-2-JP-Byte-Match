#include "wkc2.h"
struct Cn { u32 m_0; int z; int m_8; int z1[13]; u8 m_64; void* m_68; void (*m_72)(void*, int, void*, u32, int); int y1[6]; void* m_100; int y2[3]; u32 m_116; void* m_120; int y3[4]; u32 (*m_140)(u32, void*); u32 (*m_144)(void*, int, u16, u8*, int, int); };
static int __attribute__((noinline)) stub_00a4a400() { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void __attribute__((noinline)) stub_00a4a448() { __asm__ volatile ("" : : : "memory"); }
static Cn* __attribute__((noinline)) stub_00a4957c(u32) { Cn* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
extern "C" int fn_00a401b4(u8*, u16);
u32 f(u32 h, u16 v, u32 w) { if (w - 1 > 2) return 52000; u32 e = stub_00a4a400(); if (e) return e; u32 r = 2; Cn* c = stub_00a4957c(h); if (c) { u8 b[3]; b[0] = w; fn_00a401b4(b + 1, v); r = c->m_144(c->m_120, 47, 0xffff, b, 3, 64); } stub_00a4a448(); return r; }
// as ._Z1fjtj 00a4a61c
