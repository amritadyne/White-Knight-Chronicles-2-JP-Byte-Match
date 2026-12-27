#include "wkc2.h"
struct Gg { char z[9]; u8 m_9; char y[2]; char m_12[4]; }; extern Gg g_01534708_;
static u32 __attribute__((noinline)) stub_00a43dfc(char*, void*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u32 __attribute__((noinline)) stub_00a440d0() { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(void* p) { if (!p) return 2; if (!g_01534708_.m_9) { u32 r = stub_00a440d0(); if (r) return r; } return stub_00a43dfc(g_01534708_.m_12, p); }
// as ._Z1fPv 00a4412c
