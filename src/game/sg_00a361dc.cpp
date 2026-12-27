#include "wkc2.h"
struct Ps_00a361dc { char z[1032]; int m_1032; int y; int m_1040; char y2[264]; Ps_00a361dc* m_1308; }; struct Gx_00a361dc { char z[4232]; Ps_00a361dc* m_4232; }; extern "C" { extern Gx_00a361dc* g_014313c0_[]; static Ps_00a361dc* __attribute__((noinline)) stub_00a355c8(int) { Ps_00a361dc* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
u32 f_00a361dc(Ps_00a361dc** o) { if (!o) return 3; *o = stub_00a355c8(1312); if (!*o) return 20; (*o)->m_1308 = g_014313c0_[0]->m_4232; g_014313c0_[0]->m_4232 = *o; (*o)->m_1032 = 0; (*o)->m_1040 = 0; return 0; }
// as ._Z10f_00a361dcPP11Ps_00a361dc 00a361dc
