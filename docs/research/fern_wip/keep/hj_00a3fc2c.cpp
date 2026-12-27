#include "wkc2.h"
struct Gf { int z; void (*m_4)(void*); }; extern "C" { extern Gf g_015346ac_; }
extern "C" void fn_00bcdc40(void*);
int f(void** p) { if (*p) { if (g_015346ac_.m_4) g_015346ac_.m_4(*p); else fn_00bcdc40(*p); *p = 0; } return 0; }
// as ._Z1fPPv 00a3fc2c
