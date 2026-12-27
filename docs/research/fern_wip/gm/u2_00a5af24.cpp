#include "wkc2.h"
struct Pp { int a, b; };
struct Vt { int z[4]; u32 (*m_16)(void*, Pp); }; extern "C" { extern const Vt g_01354784_; }
extern "C" { extern void* g_015349d0_[]; }
u32 f(Pp p) { return g_01354784_.m_16(g_015349d0_[1], p); }
// as ._Z1f2Pp 00a5af24
