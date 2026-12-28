#include "wkc2.h"
struct Ob { u32 z0[5]; u32 m_20; u32 z1[11]; u32 m_68; u32 z2[7]; u32 m_100; u32 z3[10]; u32 m_144; u32 m_148, m_152; };
struct Rq { u32 z0[6]; int m_24; u32 m_28; u32 y[9]; char m_68[4]; };
struct Fa { u32 (*f)(const void*); const Fa* m_60; }; struct Fb { int (*f)(void*, u32, void*, u32**); };
struct Tf { u32 z0[4]; const Fb* m_16; u32 z[9]; void (*f)(void*, const void*, const void*, const void*, u32, const void*); const Fa* m_60; };
struct By16 { char c[16]; } ; struct By17 { char c[17]; };
extern const Tf g_y; extern "C" int fn_00bcdc70(const void*, const void*); extern "C" void* fn_00bc8af0(void*, const void*, u32);extern "C" { int fn_00a2c72c(void*);  }

extern "C" { int fn_00a59fdc(void*, u32*, Ob**, Ob**, int); void fn_00a5a668(void*); void* fn_00bc80a0(void*, int, u32); void* fn_00bc8580(void*, const void*, u32); }
struct Bf { u32 m_0, m_4, y[8]; u32 m_40, m_44, m_48, m_52, x[7]; };
static inline int pre(Rq* p) { if (p->m_24 == 0) { void* w = (char*)p + 100; if (fn_00a2c72c(w) != 0) p->m_24 = -987; fn_00a5a668(w); } }
static inline int go(void* a, Rq* p) { u32 t[10]; Ob* d = 0; Ob* e = 0; fn_00a59fdc(a, t, &d, &e, 0); e->m_100 = ((u32*)p)[15]; if (((u32*)p)[14] != 5) { if (e) e->m_148 = 0; g_y.f(a, p, p, (char*)p + 24, 1, 0); } else { g_y.f(a, p, p, (char*)p + 24, 0, 0); if (e->m_148 != 0) { u32* q; if (g_y.m_16->f((char*)e + 112, g_y.m_60->f((char*)p + 32), a, &q) == 0) { q[13] = e->m_148; fn_00bc8580((char*)e + 156, (char*)p + 32, 196); } } } return 228; }
int f(void* a, int b, int c, Rq* p) { pre(p); return go(a, p); }
// as ._Z1fPviiP2Rq 00a6c614
