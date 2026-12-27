#include "wkc2.h"
struct Gf_00a3fc2c { int z; void (*m_4)(void*); }; extern "C" { extern Gf_00a3fc2c g_015346ac_; }
extern "C" void fn_00bcdc40(void*); static inline void fr(void* p) { if (g_015346ac_.m_4) g_015346ac_.m_4(p); else fn_00bcdc40(p); }
int f_00a3fc2c(void** p) { if (*p) { if (!g_015346ac_.m_4) fn_00bcdc40(*p); else g_015346ac_.m_4(*p); *p = 0; } return 0; }
// as ._Z10f_00a3fc2cPPv 00a3fc2c
