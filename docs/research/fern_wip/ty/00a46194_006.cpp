// flags: -O2
#include "wkc2.h"
struct Hs { u32 m_0; float* m_4; int m_8; };
static u32 __attribute__((noinline)) stub_00a4516c(Hs**) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(const u32 i, Hs* p) { u32 h75813_ = (u32)p; u32 h75795_ = (u32)((Hs*)h75813_); u32 h75737_ = (u32)((Hs*)h75795_); const u32 h75660_ = (u32)((Hs*)h75737_); u32 h75688_ = (u32)((Hs*)h75795_); const int h75603_ = (u32)((Hs*)h75795_); if (!((Hs*)h75603_)) { stub_00a4516c(&p); return 1; } if (!((Hs*)h75795_)->m_0) return 1; if (i >= ((Hs*)h75660_)->m_4) return 1; return ((u16*)(((Hs*)h75688_)->m_8 + i * 4))[0] == 0xffff; }
// as ._Z1fjP2Hs 00a46194
