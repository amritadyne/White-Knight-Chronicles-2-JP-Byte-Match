#include "wkc2.h"
struct Pp { int a, b; };
struct Vt { int z[4]; u32 (*m_16)(void*, Pp); }; struct Ob { char z[300]; Pp p; }; extern "C" { extern Vt g_01354784_; }
extern "C" { extern void* g_015349d0_[]; }
u32 f(Ob* o) { if (!o) return 0; return g_01354784_.m_16(g_015349d0_[1], o->p); }
// as ._Z1fP2Ob 00a59f38
