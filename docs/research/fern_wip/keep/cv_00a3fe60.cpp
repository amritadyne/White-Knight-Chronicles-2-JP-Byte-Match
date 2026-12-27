#include "wkc2.h"
struct Hb { int m_0, m_4; };
static u32 __attribute__((noinline)) stub_00a3fdbc(Hb*, u32) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(const Hb* h_c, u32 n, u16 al) { Hb* h = (Hb*)h_c; if (!h || !n) return 100; h->m_4 = 0; h->m_0 = 0; if (al > 1) n = (n + al - 1) / al * al + al; u32 r = stub_00a3fdbc(h, n); if (r) return r; if (!h->m_0) return 100; h->m_4 = h->m_0; if (al > 1) { int m = h->m_4 % al; if (m) h->m_4 += al - m; } return r; }
// as ._Z1fP2Hbjt 00a3fe60
