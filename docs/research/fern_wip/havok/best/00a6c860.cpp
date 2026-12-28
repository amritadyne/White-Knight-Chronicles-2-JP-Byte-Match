#include "wkc2.h"
struct Ob { u32 z0[5]; u32 m_20; u32 z1[11]; u32 m_68; u32 z2[7]; u32 m_100; u32 z3[10]; u32 m_144; u32 m_148, m_152; };
struct Rq { u32 z0[6]; int m_24; u32 m_28; u32 y[9]; char m_68[4]; };
struct Tf { u32 z[14]; void (*f)(void*, const void*, const void*, const void*, u32, const void*); };
struct By16 { char c[16]; } ; struct By17 { char c[17]; };
extern const Tf g_y; extern "C" int fn_00bcdc70(const void*, const void*); extern "C" void* fn_00bc8af0(void*, const void*, u32);extern "C" { int fn_00a2c72c(void*);  }

extern "C" { int fn_00a59fdc(void*, u32*, Ob**, Ob**, int); void fn_00a5a668(void*); void* fn_00bc80a0(void*, int, u32); void* fn_00bc8580(void*, const void*, u32); }
struct Bf { u32 m_0, m_4, y[8]; u32 m_40, m_44, m_48, m_52, x[7]; };
int f(void* a, int b, int c, Rq* p) { Ob* d = 0; Ob* e = 0; u32 t; int r; if (p->m_24 == 0) { r = fn_00a2c72c((char*)p + 68); if (r == 0) fn_00a5a668((char*)p + 68); else p->m_24 = r; }  fn_00a59fdc(a, &t, &d, &e, 0); e->m_100 = ((u32*)p)[7]; if (((u32*)p)[6] != 5 && e) e->m_148 = 0; g_y.f(a, p, p, (char*)p + 24, 1, 0); return 196; }
// as ._Z1fPviiP2Rq 00a6c860
