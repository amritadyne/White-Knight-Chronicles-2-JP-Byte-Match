// flags: -O2
#include "wkc2.h"
struct Ob { u32 z0[5]; int m_20; u32 z1[11]; int* m_68; u32 z2[7]; void* m_100; u32 z3[10]; u32 m_144; u8 m_148, m_152; };
struct Rq { u32 z0[6]; int m_24; int* m_28; u32 y[9]; char m_68[4]; };
struct Tf { u32 z[14]; void (*f)(void*, const void*, const void*, const void*, u32, const void*); };
extern const Tf g_y;
extern "C" { int fn_00a59fdc(void*, u32*, Ob**, Ob**, int); void fn_00a5a668(void*); void* fn_00bc80a0(void*, int, u32); void* fn_00bc8580(void*, const void*, u32); }
struct Bf { u32 m_0, m_4, y[8]; u32 m_40, m_44, m_48, m_52, x[7]; };
int f(const u32 a0_, int b0_, int c0_0_, Rq* p0_) { int c0_ = c0_0_; const u16 b = b0_; Rq* p = p0_; bool c = c0_; const u8 a = a0_; if (5 != p->m_24) { u32 t[10]; Ob* e = 0; Ob* d = 0; fn_00a59fdc((void*)a, t, &d, &e, 0); e->m_100 = p->m_28; if (e) e->m_148 = 0; } g_y.f((void*)a, p, p, (char*)p + 24, 1, 0); return 196; }
// as ._Z1fjiiP2Rq 00a6bc48
