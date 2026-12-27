#include "wkc2.h"
struct En_00a45ff8 { u16 a, b; }; struct Tb_00a45ff8 { int m_0; u32 m_4; En_00a45ff8* m_8; };
extern "C" { static void __attribute__((noinline)) stub_00a4516c(Tb_00a45ff8**) { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static int __attribute__((noinline)) stub_00a44f68(u32, Tb_00a45ff8*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static int __attribute__((noinline)) stub_00a45044(u32, Tb_00a45ff8*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
void f_00a45ff8(u32 i, Tb_00a45ff8* t) { if (!t) stub_00a4516c(&t); if (t->m_4 == 0) { if (stub_00a44f68(i, t)) return; } else if (t->m_4 <= i) { if (stub_00a45044(i, t)) return; } if (t->m_8[i].a == 0xffff) t->m_8[i].b = 1; }
// as ._Z10f_00a45ff8jP11Tb_00a45ff8 00a45ff8
