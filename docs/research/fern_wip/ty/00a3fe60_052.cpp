// flags: -O2
#include "wkc2.h"
struct Hb { int m_0, m_4; };
static u32 __attribute__((noinline)) stub_00a3fdbc(Hb*, u32) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(Hb* h, u32 n, u16 al) { unsigned long long h__ = (u32)h; if (!((Hb*)(u32)h__) || !n) return 100; ((Hb*)(u32)h__)->m_4 = 0; ((Hb*)(u32)h__)->m_0 = 0; if (al > 1) n = (n + al - 1) / al * al + al; u32 r = stub_00a3fdbc(((Hb*)(u32)h__), n); if (r) return r; if (!((Hb*)(u32)h__)->m_0) return 100; ((Hb*)(u32)h__)->m_4 = h->m_0; if (al > 1) { int m = ((Hb*)(u32)h__)->m_4 % al; if (m) ((Hb*)(u32)h__)->m_4 += al - m; } return r; }
// as ._Z1fP2Hbjt 00a3fe60
