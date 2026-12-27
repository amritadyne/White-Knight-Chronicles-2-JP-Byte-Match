#include "wkc2.h"
struct Ss { char z[1100]; void* m_1100; }; struct Ft { int z[41]; u32 (*m_164)(void*, int*); }; extern "C" u32 fn_00a2e6f8(u32);
extern "C" { extern Ft* g_01531664_; }
u32 f(const Ss* s, int* o) { if (!s || !o) return 3; *o = 0; if (!s->m_1100) return 6000; if (!g_01531664_) return 15; int k; u32 r = g_01531664_->m_164(s->m_1100, &k); *o = k; return fn_00a2e6f8(r); }
// as ._Z1fPK2SsPi 00a3035c
