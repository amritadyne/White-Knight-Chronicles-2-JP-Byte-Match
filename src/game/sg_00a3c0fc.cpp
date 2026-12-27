#include "wkc2.h"
struct Qq_00a3c0fc { u32 m_0, m_4, m_8, m_12, m_16; int m_20, m_24; };
extern "C" void* fn_00bc8580(void*, const void*, u32);
extern "C" { static u32 __attribute__((noinline)) stub_00a3be08(Qq_00a3c0fc*, u32*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static u32 __attribute__((noinline)) stub_00a3be30(Qq_00a3c0fc*, u32*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
u32 f_00a3c0fc(void* p, Qq_00a3c0fc* q, u32 n) { if (!p || !q || !n) return 2; u32 a, k; a = k = 0; u32 r = stub_00a3be08(q, &a); if (r) return r; if (n > a) return 200; u32 e = stub_00a3be30(q, &k); if (e) return e; if (n <= k) { fn_00bc8580(p, (void*)(q->m_16 + q->m_0), n); return r; } fn_00bc8580(p, (void*)(q->m_16 + q->m_0), k); fn_00bc8580((char*)p + k, (void*)q->m_16, n - k); return r; }
// as ._Z10f_00a3c0fcPvP11Qq_00a3c0fcj 00a3c0fc
