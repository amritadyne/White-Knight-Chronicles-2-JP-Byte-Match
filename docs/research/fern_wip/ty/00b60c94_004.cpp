// flags: -O2
#include "wkc2.h"
struct Pk { u32 m_0; u16 m_4, m_6; u32 m_8, m_12, m_16, m_20; int m_24, m_28; }; extern "C" { void* fn_00bcdc70(const void*, const void*, u32); extern char g_011be3b8_[]; }
int f(Pk* p, u32 n) { u32 h__ = (u32)p; if (((u32)p & 15) != 0) return -8; int r = (int)fn_00bcdc70(p, g_011be3b8_, 4); if (__builtin_expect(r != 0, 0)) return -4; if (p->m_4 < 176) return -9; if (((Pk*)h__)->m_8 > n) return -7; p->m_24 = p->m_28 = 0; if (p->m_12 != 1) return -9; return p->m_8; }
// as ._Z1fP2Pkj 00b60c94
