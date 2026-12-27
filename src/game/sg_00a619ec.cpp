#include "wkc2.h"
struct Yn_00a619ec; struct Rt_00a619ec { Yn_00a619ec* a; int b; }; struct Yn_00a619ec { int z; Yn_00a619ec* m_4; int m_8; int y[2]; Yn_00a619ec* m_20; }; extern "C" { extern const Rt_00a619ec g_011bcff4_; }
static inline Rt_00a619ec mk(Yn_00a619ec* n) { Rt_00a619ec r; if (n) { r.a = n; r.b = n->m_8; return r; } return g_011bcff4_; }
static inline Rt_00a619ec mk2(Yn_00a619ec* n) { if (!n) return g_011bcff4_; Rt_00a619ec r; r.a = n; r.b = n->m_8; return r; }
static inline Rt_00a619ec mk3(Yn_00a619ec* n) { Rt_00a619ec r = { n, n->m_8 }; return r; }
Rt_00a619ec f_00a619ec(void* a, char* b) { if (!a) goto z; if (!b) return g_011bcff4_; { Yn_00a619ec* n = (Yn_00a619ec*)(b - 12); if (!n) goto z; if (!n->m_8) return g_011bcff4_; Rt_00a619ec r; r.a = n; r.b = n->m_8; return r; } z: return g_011bcff4_; }
// as ._Z10f_00a619ecPvPc 00a619ec
