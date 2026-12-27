#include "wkc2.h"
struct Gt { int z[3]; int m_12; int y[2]; u32 m_24; int y2[2]; u32 m_36; int y3[2]; u32 m_48; int y4[2]; u32 m_60; }; extern "C" { extern Gt g_01533e90_; }
static void __attribute__((noinline)) stub_00a3d018() { __asm__ volatile ("" : : : "memory"); }
void f(u32 a, u32 b, u32 c) { if (g_01533e90_.m_12) { if (a) { g_01533e90_.m_24++; g_01533e90_.m_36 += a + c; } if (b) { g_01533e90_.m_48++; g_01533e90_.m_60 += b + c; } stub_00a3d018(); } }
// as ._Z1fjjj 00a3d0cc
