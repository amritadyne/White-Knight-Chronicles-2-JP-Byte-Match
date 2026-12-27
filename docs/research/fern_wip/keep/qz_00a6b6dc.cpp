#include "wkc2.h"
struct Ob { u32 z[5]; u32 m_20; u32 y[11]; u32 m_68; u32 x[18]; u32 m_144; u32 w; u32 m_152; };
struct Rq { u32 z0[6]; int m_24; u32 m_28; };
struct Kk { u32 n, y[8]; };
struct Tf { u32 z[14]; void (*f)(void*, const void*, const void*, const void*, u32, const void*); };
extern const Tf g_y;
extern "C" { int fn_00a59fdc(void*, u32*, Ob**, Ob**, int); void* fn_00bc80a0(void*, int, u32); }
int f(void* a, int b, int c, Rq* p) { Kk n; Ob* d; Ob* e; int r = fn_00a59fdc(a, &n.n, &d, &e, 0); if (r == 0) { if (e == 0) r = -11; else { if (p->m_24 == 0 && e->m_68 != 0) e->m_20 |= 0x80000000; goto out; } } p->m_24 = r; out: g_y.f(a, p, p, &p->m_24, 1, 0); return 52; }
// as ._Z1fPviiP2Rq 00a6b6dc
