#include "wkc2.h"
struct Ob { u32 z[36]; int m_144; u32 w; int m_152; };
struct Rq { u32 z0[6]; int m_24; u32 m_28; };
struct Tf { u32 z[14]; void (*f)(void*, const void*, const void*, const void*, u32, const void*); };
struct Kk { u32 n, y[8]; }; struct Bf { u32 m_0; Kk k; u32 m_40, m_44, m_48, m_52, x[7]; };
extern const Tf g_y;
extern "C" { int fn_00a59fdc(void*, u32*, Ob**, Ob**, int); void* fn_00bc80a0(void*, int, u32); }
struct Q4 { u32 a[4]; };
int f(void* a, int b, int c, Rq* p) { Bf s; Ob* d; Ob* e; fn_00bc80a0(&s, 0, 84); int r = -1; if (fn_00a59fdc(a, &s.k.n, &d, &e, 1) == 0) { r = 16; s.m_40 = e->m_144; if (e->m_152 != 0) { s.m_52 = e->m_152; g_y.f(a, p, 0, 0, 1, &s); r = 16; } } return r; }
// as ._Z1fPviiP2Rq 00a6b7bc
