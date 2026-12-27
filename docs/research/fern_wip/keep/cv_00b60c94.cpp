#include "wkc2.h"
struct Pk { u32 m_0; u16 m_4, m_6; u32 m_8, m_12, m_16, m_20; int m_24, m_28; }; extern "C" { void* fn_00bcdc70(const void*, const void*, u32); extern char g_011be3b8_[]; }
int f(volatile Pk* p, u32 n) { if (((u32)((Pk*)p) & 15) != 0) return -8; int r = (int)fn_00bcdc70(((Pk*)p), g_011be3b8_, 4); if (r != 0) return -4; if (((Pk*)p)->m_4 < 176) return -9; if (((Pk*)p)->m_8 > n) return -7; ((Pk*)p)->m_24 = 0; ((Pk*)p)->m_28 = 0; if (((Pk*)p)->m_12 != 1) return -9; return ((Pk*)p)->m_8; }
// as ._Z1fP2Pkj 00b60c94
