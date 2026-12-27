#include "wkc2.h"
struct En_00a45980 { u16 a, b; }; struct Tb_00a45980 { int m_0; u32 m_4; En_00a45980* m_8; };
extern "C" { static void __attribute__((noinline)) stub_00a4516c(Tb_00a45980**) { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static u32 __attribute__((noinline)) stub_00a44f68(u32, Tb_00a45980*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static u32 __attribute__((noinline)) stub_00a45044(u32, Tb_00a45980*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00a44ab0(u32, u32, Tb_00a45980*) { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static void __attribute__((noinline)) stub_00a44ec0(u32, Tb_00a45980*) { __asm__ volatile ("" : : : "memory"); } }
u32 f_00a45980(u32 i, int v, Tb_00a45980* t) { u32 r = 0; if (!t) stub_00a4516c(&t); if (!t->m_4) { if (v != 0xffff) { if (stub_00a44f68(i, t)) r = 100; else stub_00a44ab0(i, v, t); } } else if (i >= t->m_4) { if (v != 0xffff) { if (stub_00a45044(i, t)) r = 100; else stub_00a44ab0(i, v, t); } } else { En_00a45980* e = &t->m_8[i]; if (e->a == 0xffff) { if (v != 0xffff) stub_00a44ab0(i, v, t); } else if (v == 0xffff) stub_00a44ec0(i, t); else e->a = v; } return r ? 100 : 0; }
// as ._Z10f_00a45980jiP11Tb_00a45980 00a45980
