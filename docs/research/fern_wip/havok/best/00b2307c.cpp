#include "wkc2.h"
extern const u32* const g_011be2fc_; struct Tb { u32 a[2]; u32 m_8[6]; u32 m_32_0, m_32_1, m_32_2, m_32_3, m_32_4, m_32_5, m_32_6; u32 m_60[6]; }; extern const Tb g_011be2fcx_;
u32 f(int i, int k) { switch (k) { case 1: if (i <= 5) return g_011be2fcx_.m_8[i]; break; case 3: case 10: if (i <= 6) return (&g_011be2fcx_.m_32_0)[i]; break; case 8: if (i <= 5) return g_011be2fcx_.m_60[i]; break; } return 0; }
// as ._Z1fii 00b2307c
