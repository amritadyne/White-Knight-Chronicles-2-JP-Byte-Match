#include "wkc2.h"
struct Ad_00a4d418 { u32 a, b, c; }; struct Cn_00a4d418 { u32 m_0; int z1; int m_8; int z2[14]; void* m_68; int z3[2]; void (*m_80)(void*, u16, const u8*, u32); void (*m_84)(void*, int); int z4[2]; void (*m_96)(void*, u16, Ad_00a4d418*, int); int z5[5]; void* m_120; int z6[2]; int (*m_132)(u32, void*); void (*m_136)(u32, int); int (*m_140)(u32, void*); int z7[2]; u32 (*m_152)(void*, int, u16, void*, int); int z8[3]; int (*m_168)(void*); };
extern "C" { static u32 __attribute__((noinline)) stub_00a4a400() { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00a4a448() { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static Cn_00a4d418* __attribute__((noinline)) stub_00a4957c(u32) { Cn_00a4d418* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static u32 __attribute__((noinline)) stub_00a4a29c(u32*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static Cn_00a4d418* __attribute__((noinline)) stub_00a492c4(u32) { Cn_00a4d418* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" void fn_00a4d754(Cn_00a4d418*);
extern "C" void fn_00a525d8(Cn_00a4d418*);
u32 f_00a4d418(u32* o, void* a) { u32 e = stub_00a4a400(); if (e) return e; u32 r = stub_00a4a29c(o); if (r == 0) { Cn_00a4d418* c = stub_00a492c4(*o); switch (*(u32*)a) { case 0: case 1: fn_00a4d754(c); break; case 2: fn_00a525d8(c); break; } r = 3; if (c->m_132) r = c->m_132(*o, a); } stub_00a4a448(); return r; }
// as ._Z10f_00a4d418PjPv 00a4d418
