#include "wkc2.h"
struct Ad { u32 a, b, c; }; struct Cn { u32 m_0; int z1; int m_8; int z2[14]; void* m_68; int z3[2]; void (*m_80)(void*, u16, const u8*, u32); void (*m_84)(void*, int); int z4[2]; void (*m_96)(void*, u16, Ad*, int); int z5[5]; void* m_120; int z6[2]; int (*m_132)(u32, void*); void (*m_136)(u32, int); int (*m_140)(u32, void*); int z7[2]; u32 (*m_152)(void*, int, u16, void*, int); int z8[3]; int (*m_168)(void*); };
extern "C" void fn_00a401d8(const u8*, u16*);
extern "C" void fn_00a402dc(const u8*, u32*);
static int __attribute__((noinline)) stub_00a49414(u32) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
extern "C" void fn_00a40114(u8*, u8);
extern "C" void fn_00a401b4(u8*, u16);
u32 f(Cn* c, int, const u8* p) { u16 x; u16 y; u16 z; u16 w; u32 l; Ad a;u8 t = *p; p++; fn_00a401d8(p, &x); p += 2; switch (t) { case 0: fn_00a402dc(p, &l); return 0; case 1: { u32 r = 0; fn_00a401d8(p, &y); fn_00a401d8(p + 2, &z); fn_00a401d8(p + 4, &w);  if (c->m_96) { a.a = y; a.b = z; a.c = w; u32 id = c->m_0; c->m_96(c->m_68, x, &a, 1); if (!stub_00a49414(id)) r = 52003; }  return r; } } return 2; }
// as ._Z1fP2CniPKh 00a496e8
