#include "wkc2.h"
struct En { u16 a, b; }; struct Tb { int m_0; u32 m_4; En* m_8; };
static void __attribute__((noinline)) stub_00a4516c(Tb**) { __asm__ volatile ("" : : : "memory"); }
static u32 __attribute__((noinline)) stub_00a44f68(u32, Tb*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u32 __attribute__((noinline)) stub_00a45044(u32, Tb*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void __attribute__((noinline)) stub_00a44ab0(u32, u32, Tb*) { __asm__ volatile ("" : : : "memory"); }
static void __attribute__((noinline)) stub_00a44ec0(u32, Tb*) { __asm__ volatile ("" : : : "memory"); }
u32 f(u32 i, int v, Tb* t) { u32 r = 0; if (!t) stub_00a4516c(&t); if (!t->m_4) { if (v != 0xffff) { if (stub_00a44f68(i, t)) r = 100; else stub_00a44ab0(i, v, t); } } else if (i >= t->m_4) { if (v != 0xffff) { if (stub_00a45044(i, t)) r = 100; else stub_00a44ab0(i, v, t); } } else { En* e = &t->m_8[i]; if (e->a == 0xffff) { if (v != 0xffff) stub_00a44ab0(i, v, t); } else if (v == 0xffff) stub_00a44ec0(i, t); else e->a = v; } return r ? 100 : 0; }
// as ._Z1fjiP2Tb 00a45980
