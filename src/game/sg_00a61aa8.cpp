#include "wkc2.h"
struct Yn_00a61aa8; struct Rt_00a61aa8 { Yn_00a61aa8* a; int b; }; struct Yn_00a61aa8 { int z; Yn_00a61aa8* m_4; int m_8; int y[2]; Yn_00a61aa8* m_20; }; extern "C" { extern const Rt_00a61aa8 g_011bcff4_; }
static inline Rt_00a61aa8 mk(Yn_00a61aa8* n) { Rt_00a61aa8 r; if (n) { r.a = n; r.b = n->m_8; return r; } return g_011bcff4_; }
static inline Rt_00a61aa8 mk2(Yn_00a61aa8* n) { if (!n) return g_011bcff4_; Rt_00a61aa8 r; r.a = n; r.b = n->m_8; return r; }
static inline Rt_00a61aa8 mk3(Yn_00a61aa8* n) { Rt_00a61aa8 r = { n, n->m_8 }; return r; }
Rt_00a61aa8 f_00a61aa8(void* a, Rt_00a61aa8 p) { if (!a) return g_011bcff4_; if (!p.a) return g_011bcff4_; if (p.a->m_8 != p.b) return g_011bcff4_; Rt_00a61aa8 r; r.a = p.a->m_4; r.b = r.a ? r.a->m_8 : 0; return r; }
// as ._Z10f_00a61aa8Pv11Rt_00a61aa8 00a61aa8
