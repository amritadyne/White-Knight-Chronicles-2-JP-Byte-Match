#include "wkc2.h"
struct Fd { char z[48]; void* m_48; };struct Bk { void (*m_0)(u32, u32); int m_4; u8 m_8; void* m_12; int* m_16; u32 m_20, m_24; void* m_28; Fd* m_32; int m_36; void* m_40; u32 m_44; u8 m_48; int y[5]; void* m_72; };extern "C" { extern Bk g_015346b8_; }
static u32 __attribute__((noinline)) stub_00a41c5c(u32, u32, u32) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static inline int gt(u32 a, u32 b) { return a > b; }
static inline bool gr(const u32& a, const u32& b) { return a > b; }
u32 f(u32* o, u32 n, u32 a) { if (!g_015346b8_.m_16) return 5; u32 k = g_015346b8_.m_16[n]; u32 l; l = g_015346b8_.m_24; if (k > l) return 1003; g_015346b8_.m_16[n] = k + 1; u32 r = stub_00a41c5c(k, n, a); if (r) return r; *o = k; if (g_015346b8_.m_0) g_015346b8_.m_0(k, n); return r; }
// as ._Z1fPjjj 00a41c68
