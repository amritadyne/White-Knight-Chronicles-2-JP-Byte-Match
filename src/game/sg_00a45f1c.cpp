#include "wkc2.h"
struct En_00a45f1c { u16 a, b; }; struct Tb_00a45f1c { int m_0; u32 m_4; En_00a45f1c* m_8; };
extern "C" { static void __attribute__((noinline)) stub_00a4516c(Tb_00a45f1c**) { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static void __attribute__((noinline)) stub_00a44ec0(u32, Tb_00a45f1c*) { __asm__ volatile ("" : : : "memory"); } }
void f_00a45f1c(u32 c, Tb_00a45f1c* t) { if (!t) stub_00a4516c(&t); if (c != 0xffff && t->m_0 && t->m_4) { for (u32 i = 0; i < t->m_4; i++) if (t->m_8[i].a == c) stub_00a44ec0(i, t); } }
// as ._Z10f_00a45f1cjP11Tb_00a45f1c 00a45f1c
