#include "wkc2.h"
struct En_00a45bbc { u16 a, b; }; struct Tb_00a45bbc { int m_0; u32 m_4; En_00a45bbc* m_8; };
extern "C" { static void __attribute__((noinline)) stub_00a4516c(Tb_00a45bbc**) { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static u32 __attribute__((noinline)) stub_00a44f68(u32, Tb_00a45bbc*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static u32 __attribute__((noinline)) stub_00a45044(u32, Tb_00a45bbc*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00a44ab0(u32, u32, Tb_00a45bbc*) { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static void __attribute__((noinline)) stub_00a44ec0(u32, Tb_00a45bbc*) { __asm__ volatile ("" : : : "memory"); } }
u32 f_00a45bbc(u32 i, int* v, Tb_00a45bbc* t) { u32 r = 2; if (!t) stub_00a4516c(&t); if (*v != 0xffff) { if (!t->m_4) { if (stub_00a44f68(i, t)) r = 100; else { stub_00a44ab0(i, *v, t); r = 0; } } else if (i >= t->m_4) { if (stub_00a45044(i, t)) r = 100; else { stub_00a44ab0(i, *v, t); r = 0; } } else { En_00a45bbc* e = &t->m_8[i]; if (e->a != 0xffff) { *v = e->a; r = 2; } else { stub_00a44ab0(i, *v, t); r = 0; } } } return r; }
// as ._Z10f_00a45bbcjPiP11Tb_00a45bbc 00a45bbc
