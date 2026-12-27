#include "wkc2.h"
struct Yn_00a61950; struct Rt_00a61950 { Yn_00a61950* a; int b; }; struct Yn_00a61950 { int z; Yn_00a61950* m_4; int m_8; int y[2]; Yn_00a61950* m_20; }; extern "C" { extern const Rt_00a61950 g_011bcff4_; }
static inline Rt_00a61950 mk(Yn_00a61950* n) { Rt_00a61950 r; if (n) { r.a = n; r.b = n->m_8; return r; } return g_011bcff4_; }
static inline Rt_00a61950 mk2(Yn_00a61950* n) { if (!n) return g_011bcff4_; Rt_00a61950 r; r.a = n; r.b = n->m_8; return r; }
static inline Rt_00a61950 mk3(Yn_00a61950* n) { Rt_00a61950 r = { n, n->m_8 }; return r; }
Rt_00a61950 f_00a61950(const Yn_00a61950* x) { if (x) return mk(x->m_20); return g_011bcff4_; }
// as ._Z10f_00a61950PK11Yn_00a61950 00a61950
