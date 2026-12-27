#include "wkc2.h"
struct Qq_00a3c3fc { u32 m_0, m_4, m_8, m_12; void* m_16; int m_20, m_24; };
extern "C" { static u32 __attribute__((noinline)) stub_00a3be08(Qq_00a3c3fc*, u32*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static u32 __attribute__((noinline)) stub_00a3c0fc(void*, u32, u32) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static u32 __attribute__((noinline)) stub_00a3bde0(Qq_00a3c3fc*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static u32 __attribute__((noinline)) stub_00a3c25c(u32, void*, u32) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
u32 f_00a3c3fc(Qq_00a3c3fc* q, int m, void* p) { if (!q) return 2; u32 a = 0; if (m == 0) { if (q->m_24) return 2; } else if (!p) return 2; if (!q->m_0) return 0; u32 r = stub_00a3be08(q, &a); if (r) return r; if (!a) { q->m_0 = 0; q->m_4 = 0; return r; } if (m != 1) return r; u32 e = stub_00a3c0fc(p, (u32)q, a); r = e; if (e == 0) { e = stub_00a3bde0(q); r = e; if (e == 0) r = stub_00a3c25c((u32)q, p, a); } return r; }
// as ._Z10f_00a3c3fcP11Qq_00a3c3fciPv 00a3c3fc
