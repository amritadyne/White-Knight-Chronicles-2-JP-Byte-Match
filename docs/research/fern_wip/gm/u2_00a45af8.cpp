#include "wkc2.h"
struct En { u16 a, b; }; struct Tb { int m_0; u32 m_4; En* m_8; };
static void __attribute__((noinline)) stub_00a4516c(Tb**) { __asm__ volatile ("" : : : "memory"); }
static void __attribute__((noinline)) stub_00a44ec0(u32, Tb*) { __asm__ volatile ("" : : : "memory"); }
u32 f(u32 i, u32 c, Tb* t) { if (!t) stub_00a4516c(&t); if (c != 0xffff && t->m_0 && i < t->m_4 && t->m_8[i].a == c) { stub_00a44ec0(i, t); return 0; } return 2; }
// as ._Z1fjjP2Tb 00a45af8
