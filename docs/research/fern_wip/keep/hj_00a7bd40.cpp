#include "wkc2.h"
struct Bb { s16 m_0; short a; int z[2]; void* m_12; int y[5]; int m_36; int x; }; struct El { char z[50]; u8 m_50; char y[5]; Bb m_56, m_96; char x[12]; }; struct Gx { char z[160]; El* m_160; int m_164; int m_168, m_172; }; extern "C" void fn_00bc80a0(void*, int, u32);
extern "C" { extern Gx g_01534ab0_; }
void f() { for (int i = 0; i < g_01534ab0_.m_164; i++) { El* e = &g_01534ab0_.m_160[i]; if (e->m_50) { fn_00bc80a0(e->m_56.m_12, 0, e->m_56.m_0 * 4); fn_00bc80a0(e->m_96.m_12, 0, e->m_96.m_0 * 4); e->m_50 = 0; e->m_56.m_36 = 0; e->m_96.m_36 = 0; } } g_01534ab0_.m_172 = 0; }
// as ._Z1fv 00a7bd40
