#include "wkc2.h"
struct Hs_00a45eb4 { u32 m_0; u32 m_4; u32 m_8; };
extern "C" { static u32 __attribute__((noinline)) stub_00a4516c(Hs_00a45eb4**) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
void f_00a45eb4(u32& o, Hs_00a45eb4* p) { if (&*p == 0) stub_00a4516c(&p); o = p->m_4; }
// as ._Z10f_00a45eb4RjP11Hs_00a45eb4 00a45eb4
