#include "wkc2.h"
struct Va_00a88434 { char z[16]; u8 m_16; char y[55]; }; struct Vb_00a88434 { char z[16]; u8 m_16; char y[343]; }; struct Vs_00a88434 { char z[4]; u8 m_4; char y[51]; signed char m_56; u8 m_57; short m_58; char x[12]; }; struct Gv_00a88434 { char z[8]; Vs_00a88434* m_8; char y[52]; int m_64; char x[224]; Va_00a88434* m_292; char w[40]; Vb_00a88434* m_336; }; extern Gv_00a88434 g_01534ce0_;
void f_00a88434(int id) { Vs_00a88434* s = &g_01534ce0_.m_8[id]; if (s->m_58 >= 0) { if (!s->m_57) { switch (s->m_56) { case 0: g_01534ce0_.m_292[s->m_58].m_16 = g_01534ce0_.m_64 + 2; break; case 1: g_01534ce0_.m_336[s->m_58].m_16 = g_01534ce0_.m_64 + 2; break; } } s->m_56 = -1; s->m_58 = -1; s->m_57 = 0; } s->m_4 &= ~1; }
// as ._Z10f_00a88434i 00a88434
