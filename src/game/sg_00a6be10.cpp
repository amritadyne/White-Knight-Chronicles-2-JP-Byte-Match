#include "wkc2.h"
struct Ob_00a6be10 { u32 z0[5]; u32 m_20; u32 z1[11]; u32 m_68; u32 z2[7]; u32 m_100; u32 z3[10]; u32 m_144; u32 m_148, m_152; };
struct Rq_00a6be10 { u32 z0[6]; int m_24; u32 m_28; u32 y[9]; char m_68[4]; };
struct Tf_00a6be10 { u32 z[14]; void (*f)(void*, const void*, const void*, const void*, u32, const void*); };
extern const Tf_00a6be10 g_y;
extern "C" { int fn_00a59fdc(void*, u32*, Ob_00a6be10**, Ob_00a6be10**, int); void fn_00a5a668(void*); void* fn_00bc80a0(void*, int, u32); void* fn_00bc8580(void*, const void*, u32); }
struct Bf_00a6be10 { u32 m_0, m_4, y[8]; u32 m_40, m_44, m_48, m_52, x[7]; };
int f_00a6be10(void* a, int b, int c, Rq_00a6be10* p) { struct { u32 a, b, c; u32 d[49]; } s; s.a = 2; s.b = 0; s.c = 0; fn_00bc8580(s.d, p, 196); g_y.f(a, &s, s.d, s.d + 6, 1, 0); return 196; }
// as ._Z10f_00a6be10PviiP11Rq_00a6be10 00a6be10
