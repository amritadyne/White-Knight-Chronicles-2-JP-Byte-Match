#include "wkc2.h"
struct Gz_00a4d52c { char z[140]; void* m_140; u32 m_144; int m_148; char m_152[20]; int m_172; }; struct Ad_00a4d52c { u32 a, b, c; }; struct Cn_00a4d52c { u32 m_0; int z1; int m_8; int z2[14]; void* m_68; int z3[2]; void (*m_80)(void*, u16, const u8*, u32); void (*m_84)(void*, int); int z4[2]; void (*m_96)(void*, u16, Ad_00a4d52c*, int); int z5[5]; void* m_120; int z6[2]; int (*m_132)(u32, void*); void (*m_136)(u32, int); int (*m_140)(u32, void*); int z7[2]; u32 (*m_152)(void*, int, u16, void*, int); int z8[3]; int (*m_168)(void*); };
Gz_00a4d52c g_015348e4_ = {1};
extern "C" { static u32 __attribute__((noinline)) stub_00a4a400() { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00a4a448() { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static Cn_00a4d52c* __attribute__((noinline)) stub_00a4957c(u32) { Cn_00a4d52c* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00a4a250(u32) { __asm__ volatile ("" : : : "memory"); } }
extern "C" u32 fn_00a40cb0(void*);
extern "C" int fn_00a3fc2c(u32);
extern "C" void fn_00a524cc();
extern "C" void fn_00a525d0();
u32 f_00a4d52c() { u32 r = stub_00a4a400(); if (r) return r; if (g_015348e4_.m_172 == 1) { for (u32 i = 0; i < g_015348e4_.m_144; i++) { Cn_00a4d52c* c = stub_00a4957c(i); if (c) { if (c->m_136) c->m_136(i, 6); stub_00a4a250(i); } } if (g_015348e4_.m_140) fn_00a3fc2c((u32)&g_015348e4_.m_140); g_015348e4_.m_140 = 0; g_015348e4_.m_144 = 0; fn_00a524cc(); fn_00a525d0(); } g_015348e4_.m_172--; stub_00a4a448(); if (g_015348e4_.m_172 == 0) { g_015348e4_.m_148 = 0; r = fn_00a40cb0(g_015348e4_.m_152); } return r; }
// as ._Z10f_00a4d52cv 00a4d52c
