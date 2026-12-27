#include "wkc2.h"
struct Ms { u32 m_0; u32 m_4; u32 m_8; u32 m_12; u32 m_16; u32 m_20; int m_24; }; struct Hd { u32 a, b, c; }; struct Cb { char z[60]; void (*m_60)(Ms*); u32 m_64; char y[40]; void (*m_108)(Ms*); u32 m_112; }; extern "C" { extern Cb g_01533e18_; }
static inline void ini(Ms* m) { m->m_0 = 0; m->m_4 = 0; m->m_24 = 0; m->m_8 = 0; m->m_12 = 0; m->m_16 = 0; m->m_20 = 0; }
void f(u32 a, u32 b, const u8* p, u32 k) { switch (k) { case 0: break; case 1: { Hd d; Ms m; ini(&m); for (int i = 0; i < 12; i++) ((u8*)&d)[i] = p[i]; m.m_0 = a; m.m_4 = b; m.m_12 = d.a; m.m_8 = d.b; m.m_16 = d.c; if (g_01533e18_.m_60) { m.m_24 = g_01533e18_.m_64; g_01533e18_.m_60(&m); } if (g_01533e18_.m_108) { m.m_24 = g_01533e18_.m_112; g_01533e18_.m_108(&m); } } } }
// as ._Z1fjjPKhj 00a390d4
