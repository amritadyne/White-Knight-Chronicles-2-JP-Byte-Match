#include "wkc2.h"
struct Fd_00a42198 { char z[48]; void* m_48; };struct Bk_00a42198 { void (*m_0)(int, u32); int m_4; u8 m_8; int* m_12; int* m_16; u32 m_20, m_24; int* m_28; Fd_00a42198* m_32; int m_36; int* m_40; u32 m_44; u8 m_48; int y[5]; void* m_72; };extern "C" int fn_00a3fc2c(void**);
extern "C" Bk_00a42198 g_015346b8_ = {0};
u32 f_00a42198() { if (!g_015346b8_.m_36) return 1000; if (--g_015346b8_.m_36 == 0) { if (g_015346b8_.m_32) { for (int i = 0; i < 256; i++) { if (g_015346b8_.m_32[i].m_48) fn_00a3fc2c((void**)&g_015346b8_.m_32[i].m_48);  } fn_00a3fc2c((void**)&g_015346b8_.m_32);  } if (g_015346b8_.m_16) fn_00a3fc2c((void**)&g_015346b8_.m_16); if (g_015346b8_.m_12) fn_00a3fc2c((void**)&g_015346b8_.m_12); if (g_015346b8_.m_40) fn_00a3fc2c((void**)&g_015346b8_.m_40); if (g_015346b8_.m_28) fn_00a3fc2c((void**)&g_015346b8_.m_28);  g_015346b8_.m_8 = 0; } return 0; }
// as ._Z10f_00a42198v 00a42198
