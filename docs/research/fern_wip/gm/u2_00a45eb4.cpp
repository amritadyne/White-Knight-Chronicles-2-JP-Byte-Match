#include "wkc2.h"
struct Hs { u32 m_0; u32 m_4; u32 m_8; };
static u32 __attribute__((noinline)) stub_00a4516c(Hs**) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
void f(u32& o, Hs* p) { if (&*p == 0) stub_00a4516c(&p); o = p->m_4; }
// as ._Z1fRjP2Hs 00a45eb4
