#include "wkc2.h"
struct Gg_00a4412c { char z[9]; u8 m_9; char y[2]; char m_12[4]; }; extern Gg_00a4412c g_01534708_;
extern "C" { static u32 __attribute__((noinline)) stub_00a43dfc(char*, void*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static u32 __attribute__((noinline)) stub_00a440d0() { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
u32 f_00a4412c(void* p) { if (!p) return 2; if (!g_01534708_.m_9) { u32 r = stub_00a440d0(); if (r) return r; } return stub_00a43dfc(g_01534708_.m_12, p); }
// as ._Z10f_00a4412cPv 00a4412c
