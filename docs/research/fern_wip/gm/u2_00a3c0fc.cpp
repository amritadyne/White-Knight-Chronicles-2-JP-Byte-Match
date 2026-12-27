#include "wkc2.h"
struct Qq { u32 m_0, m_4, m_8, m_12, m_16; int m_20, m_24; };
extern "C" void* fn_00bc8580(void*, const void*, u32);
static u32 __attribute__((noinline)) stub_00a3be08(Qq*, u32*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u32 __attribute__((noinline)) stub_00a3be30(Qq*, u32*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(void* p, Qq* q, u32 n) { if (!p || !q || !n) return 2; u32 a, k; a = k = 0; u32 r = stub_00a3be08(q, &a); if (r) return r; if (n > a) return 200; u32 e = stub_00a3be30(q, &k); if (e) return e; if (n <= k) { fn_00bc8580(p, (void*)(q->m_16 + q->m_0), n); return r; } fn_00bc8580(p, (void*)(q->m_16 + q->m_0), k); fn_00bc8580((char*)p + k, (void*)q->m_16, n - k); return r; }
// as ._Z1fPvP2Qqj 00a3c0fc
