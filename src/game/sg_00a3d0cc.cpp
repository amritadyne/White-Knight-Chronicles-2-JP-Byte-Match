#include "wkc2.h"
struct Gt_00a3d0cc { int z[3]; int m_12; int y[2]; u32 m_24; int y2[2]; u32 m_36; int y3[2]; u32 m_48; int y4[2]; u32 m_60; }; extern "C" { extern Gt_00a3d0cc g_01533e90_; }
extern "C" { static void __attribute__((noinline)) stub_00a3d018() { __asm__ volatile ("" : : : "memory"); } }
void f_00a3d0cc(u32 a, u32 b, u32 c) { if (g_01533e90_.m_12) { if (a) { g_01533e90_.m_24++; g_01533e90_.m_36 += a + c; } if (b) { g_01533e90_.m_48++; g_01533e90_.m_60 += b + c; } stub_00a3d018(); } }
// as ._Z10f_00a3d0ccjjj 00a3d0cc
