#include "wkc2.h"
struct Ms_00a390d4 { u32 m_0; u32 m_4; u32 m_8; u32 m_12; u32 m_16; u32 m_20; int m_24; }; struct Hd_00a390d4 { u32 a, b, c; }; struct Cb_00a390d4 { char z[60]; void (*m_60)(Ms_00a390d4*); u32 m_64; char y[40]; void (*m_108)(Ms_00a390d4*); u32 m_112; }; extern "C" { extern Cb_00a390d4 g_01533e18_; }
static inline void ini(Ms_00a390d4* m) { __builtin_memset(m, 0, 28); }
void f_00a390d4(u32 a, u32 b, const u8* p, u32 k) { if (k > 1) return; if (k != 1) return; Hd_00a390d4 d; Ms_00a390d4 m; ini(&m); __builtin_memcpy(&d, p, 12); m.m_0 = a; m.m_4 = b; m.m_12 = d.a; m.m_8 = d.b; m.m_16 = d.c; if (g_01533e18_.m_60) { m.m_24 = g_01533e18_.m_64; g_01533e18_.m_60(&m); } if (g_01533e18_.m_108) { m.m_24 = g_01533e18_.m_112; g_01533e18_.m_108(&m); } }
// as ._Z10f_00a390d4jjPKhj 00a390d4
