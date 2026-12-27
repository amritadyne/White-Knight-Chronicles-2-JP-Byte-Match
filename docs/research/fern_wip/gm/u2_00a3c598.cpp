#include "wkc2.h"
struct Qq { u32 m_0, m_4, m_8, m_12; void* m_16; int m_20, m_24; };
static u32 __attribute__((noinline)) stub_00a3be90(Qq*, u32*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u32 __attribute__((noinline)) stub_00a3c544(Qq*, int) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(Qq* q, u32 n) { if (!q) return 2; if (!n) return 0; u32 a = 0; u32 r = stub_00a3be90(q, &a); if (r) return r; if (n > a) return 200; if (n < q->m_8 - q->m_4) q->m_4 += n; else q->m_4 = n - (q->m_8 - q->m_4); q->m_12 += n; if (q->m_24) return r; return stub_00a3c544(q, 0); }
// as ._Z1fP2Qqj 00a3c598
