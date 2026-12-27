#include "wkc2.h"
struct Fd { char z[48]; void* m_48; };struct Bk { void (*m_0)(int, u32); int m_4; u8 m_8; void* m_12; int* m_16; u32 m_20, m_24; void* m_28; Fd* m_32; int m_36; void* m_40; u32 m_44; u8 m_48; int y[5]; void* m_72; };extern "C" int fn_00a3fc2c(void**);
static inline void fr(void** p) { if (*p) fn_00a3fc2c(p); }
extern "C" Bk g_015346b8_ = {0};
u32 f() { if (!g_015346b8_.m_36) return 1000; if (--g_015346b8_.m_36 == 0) { if (g_015346b8_.m_32) { for (int i = 0; i < 256; i++) { if (g_015346b8_.m_32[i].m_48) fn_00a3fc2c((void**)&g_015346b8_.m_32[i].m_48);  } fn_00a3fc2c((void**)&g_015346b8_.m_32);  } if (g_015346b8_.m_16) fn_00a3fc2c((void**)&g_015346b8_.m_16); if (g_015346b8_.m_12) fn_00a3fc2c((void**)&g_015346b8_.m_12); if (g_015346b8_.m_40) fn_00a3fc2c((void**)&g_015346b8_.m_40); if (g_015346b8_.m_28) fn_00a3fc2c((void**)&g_015346b8_.m_28);  g_015346b8_.m_8 = 0; } return 0; }
// as ._Z1fv 00a42198
