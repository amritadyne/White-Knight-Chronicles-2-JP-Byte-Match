#include "wkc2.h"
struct Ob { u32 z0[5]; u32 m_20; u32 z1[11]; u32 m_68; u32 z2[7]; u32 m_100; u32 z3[10]; u32 m_144; u32 m_148, m_152; };
struct Rq { u32 z0[6]; int m_24; u32 m_28; u32 y[9]; char m_68[4]; };
struct Tf { u32 z[14]; void (*f)(void*, const void*, const void*, const void*, u32, const void*); };
extern const Tf g_y;
extern "C" { int fn_00a59fdc(void*, u32*, Ob**, Ob**, int); void fn_00a5a668(void*); void* fn_00bc80a0(void*, int, u32); void* fn_00bc8580(void*, const void*, u32); }
struct Bf { u32 m_0, m_4, y[8]; u32 m_40, m_44, m_48, m_52, x[7]; };
int f(void* a, int b, int c, Rq* p) { Bf s; Ob* d; Ob* e; fn_00bc80a0(&s, 0, 84); if (fn_00a59fdc(a, &s.m_4, &d, &e, 1) != 0) return -1; if (e->m_152 != 0) { s.m_52 = e->m_152; g_y.f(a, p, 0, 0, 1, &s); } s.m_40 = e->m_144; return 16; }
// as ._Z1fPviiP2Rq 00a6b7bc
