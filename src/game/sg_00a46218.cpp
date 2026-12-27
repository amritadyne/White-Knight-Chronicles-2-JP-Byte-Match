#include "wkc2.h"
struct Hs_00a46218 { u32 m_0; u32 m_4; u32 m_8; };
extern "C" { static u32 __attribute__((noinline)) stub_00a4516c(Hs_00a46218**) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
u32 f_00a46218(u32 i, int k, Hs_00a46218* p) { if (!p) { stub_00a4516c(&p); return 0; } if (k != 0xffff && p->m_0 && p->m_4 > i) return *(u16*)(i * 4 + p->m_8) == k; return 0; }
// as ._Z10f_00a46218jiP11Hs_00a46218 00a46218
