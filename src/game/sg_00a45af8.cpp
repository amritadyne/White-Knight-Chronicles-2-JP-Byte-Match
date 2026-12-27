#include "wkc2.h"
struct En_00a45af8 { u16 a, b; }; struct Tb_00a45af8 { int m_0; u32 m_4; En_00a45af8* m_8; };
extern "C" { static void __attribute__((noinline)) stub_00a4516c(Tb_00a45af8**) { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static void __attribute__((noinline)) stub_00a44ec0(u32, Tb_00a45af8*) { __asm__ volatile ("" : : : "memory"); } }
u32 f_00a45af8(u32 i, u32 c, Tb_00a45af8* t) { if (!t) stub_00a4516c(&t); if (c != 0xffff && t->m_0 && i < t->m_4 && t->m_8[i].a == c) { stub_00a44ec0(i, t); return 0; } return 2; }
// as ._Z10f_00a45af8jjP11Tb_00a45af8 00a45af8
