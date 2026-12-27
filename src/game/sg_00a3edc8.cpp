#include "wkc2.h"
struct T14_00a3edc8 { int a[14]; }; struct Gt_00a3edc8 { int m_0; void* m_4; void (*m_8)(u64, int); int m_12; T14_00a3edc8 m_16; int y0[2]; char m_80[548]; int m_628; }; extern "C" { extern Gt_00a3edc8 g_01533e90_; }
struct Ft_00a3edc8 { u32 (*m_0)(); void (*m_4)(); }; extern "C" { extern Ft_00a3edc8* g_0153165c_; void* fn_00bc80a0(void*, int, u32); void* memset(void*, int, u32); }
extern "C" void fn_00a440d0();
extern "C" { static void __attribute__((noinline)) stub_00a3dd4c() { __asm__ volatile ("" : : : "memory"); } }
u32 f_00a3edc8() { if (!g_0153165c_) return 5; if (g_01533e90_.m_628 == 0) { u32 r = g_0153165c_->m_0(); if (r) return r; fn_00a440d0(); stub_00a3dd4c(); fn_00bc80a0(g_01533e90_.m_80, 0, 548); g_01533e90_.m_0 = 0; g_01533e90_.m_4 = 0; g_01533e90_.m_8 = 0; } g_01533e90_.m_628++; return 0; }
// as ._Z10f_00a3edc8v 00a3edc8
