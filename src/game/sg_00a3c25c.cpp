#include "wkc2.h"
struct Qq_00a3c25c { u32 m_0, m_4, m_8, m_12, m_16; int m_20, m_24; };
extern "C" void* fn_00bc8580(void*, const void*, u32);
extern "C" { static u32 __attribute__((noinline)) stub_00a3be90(Qq_00a3c25c*, u32*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
u32 f_00a3c25c(Qq_00a3c25c* q, void* p, u32 n) { if (!q || !p || !n) return 2; u32 a = 0; u32 r = stub_00a3be90(q, &a); if (r) return r; if (n > a) return 200; u32 k = q->m_8 - q->m_4; if (n <= k) { fn_00bc8580((void*)(q->m_4 + q->m_16), p, n); q->m_4 += n; q->m_12 += n; if (q->m_8 == q->m_4) q->m_4 = 0; return r; } fn_00bc8580((void*)(q->m_4 + q->m_16), p, k); q->m_12 += k; n -= k; fn_00bc8580((void*)q->m_16, (char*)p + k, n); q->m_4 = n; q->m_12 += n; return r; }
// as ._Z10f_00a3c25cP11Qq_00a3c25cPvj 00a3c25c
