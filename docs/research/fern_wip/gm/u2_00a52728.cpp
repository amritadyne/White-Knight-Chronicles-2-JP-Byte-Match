#include "wkc2.h"
struct Tt { int z[3]; void** m_12; }; struct Sy { char z[120]; Tt* m_120; }; struct Ft { int z[4]; u32 (*m_16)(void*, void*); }; extern "C" { extern Ft* g_01531668_; }
extern "C" int fn_00a5265c(Tt*);
u32 f(Sy* s, void* x) { Tt* t = s->m_120; if (fn_00a5265c(t) != 1) return 2; if (!t->m_12) return 3; if (!g_01531668_) return 7; return g_01531668_->m_16(*t->m_12, x); }
// as ._Z1fP2SyPv 00a52728
