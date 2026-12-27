#include "wkc2.h"
struct En_00a45ce4 { u16 a, b; }; struct Tb_00a45ce4 { int m_0; u32 m_4; En_00a45ce4* m_8; };
extern "C" { static void __attribute__((noinline)) stub_00a4516c(Tb_00a45ce4**) { __asm__ volatile ("" : : : "memory"); } }
void f_00a45ce4(u32 i, u32* o, Tb_00a45ce4* t) { *o = 0xffff; if (!t) stub_00a4516c(&t); if (t->m_0 && t->m_8 && i < t->m_4 && t->m_8[i].a != 0xffff) *o = t->m_8[i].a; }
// as ._Z10f_00a45ce4jPjP11Tb_00a45ce4 00a45ce4
