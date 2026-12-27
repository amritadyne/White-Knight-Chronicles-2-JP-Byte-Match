#include "wkc2.h"
struct Qq_00a3c6b4 { u32 m_0, m_4, m_8, m_12; void* m_16; int m_20, m_24; };
extern "C" { static u32 __attribute__((noinline)) stub_00a3be08(Qq_00a3c6b4*, u32*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static u32 __attribute__((noinline)) stub_00a3c544(Qq_00a3c6b4*, int) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
u32 f_00a3c6b4(Qq_00a3c6b4* q, u32 n) { if (!q) return 2; if (!n) return 0; u32 a = 0; u32 r = stub_00a3be08(q, &a); if (r) return r; if (n > a) return 200; if (n < q->m_8 - q->m_0) q->m_0 += n; else q->m_0 = n - (q->m_8 - q->m_0); q->m_12 -= n; if (q->m_24) return r; return stub_00a3c544(q, 0); }
// as ._Z10f_00a3c6b4P11Qq_00a3c6b4j 00a3c6b4
