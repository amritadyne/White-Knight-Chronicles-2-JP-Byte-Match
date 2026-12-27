#include "wkc2.h"
extern "C" u32 fn_00a2e6f8(u32);
static inline u32 ck(u32 x) { return fn_00a2e6f8(x); }
struct O3_00a39580 { u16 a, b; };struct Ft_00a39580 { int z[36]; u32 (*m_f)(void*, u16, O3_00a39580*); };struct Ev_00a39580 { int m_0; u32 m_4; int m_8, m_12, m_16, m_20; }; struct Gg_00a39580 { int m_0; int z[16]; void (*m_f)(Ev_00a39580*); int m_72; };
extern "C" { extern Gg_00a39580 g_01533e18_; }
extern "C" { extern Ft_00a39580* g_01531664_; }
u32 f_00a39580(void* a, u16 id) { O3_00a39580 o; Ev_00a39580 v; u32 e = ck(g_01531664_->m_f(a, id, &o)); u32 r = e; if (e == 0) { v.m_4 = id; v.m_0 = g_01533e18_.m_0; v.m_20 = g_01533e18_.m_72; v.m_16 = e; v.m_12 = o.b; v.m_8 = o.a; g_01533e18_.m_f(&v); r = 0; } return r; }
// as ._Z10f_00a39580Pvt 00a39580
