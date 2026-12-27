#include "wkc2.h"
extern "C" u32 fn_00a2e6f8(u32);
static inline u32 ck(u32 x) { return fn_00a2e6f8(x); }
struct O3 { u16 a, b; };struct Ft { int z[36]; u32 (*m_f)(void*, u16, O3*); };struct Ev { int m_0; u32 m_4; int m_8, m_12, m_16, m_20; }; struct Gg { int m_0; int z[16]; void (*m_f)(Ev*); int m_72; };
extern "C" { extern Gg g_01533e18_; }
extern "C" { extern Ft* g_01531664_; }
u32 f(void* a, u16 id) { O3 o; Ev v; u32 e = ck(g_01531664_->m_f(a, id, &o)); u32 r = e; if (e == 0) { v.m_16 = 0; v.m_4 = id; v.m_12 = o.b; v.m_0 = g_01533e18_.m_0; v.m_8 = o.a; v.m_20 = g_01533e18_.m_72; g_01533e18_.m_f(&v); r = 0; } return r; }
// as ._Z1fPvt 00a39580
