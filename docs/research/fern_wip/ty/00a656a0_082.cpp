// flags: -O2
#include "wkc2.h"
struct Pq { int a, b; }; struct Bt { int z; int m_4; int y; u32 m_12; }; struct Vt { int z[2]; void (*m_8)(Pq*, int, u16, int); }; extern "C" { extern Vt g_01354810_; }
static u16 __attribute__((noinline)) stub_00a64d6c(Bt*) { u16 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a654c8(Bt*, u64) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
int f(Bt* b) { unsigned long long h__ = (u32)b; if (!b) return -21; for (;;) { u16 k = stub_00a64d6c(b); if (k == 0xffff || !b->m_12) return 0; Pq i; g_01354810_.m_8(&i, ((Bt*)(u32)h__)->m_4, k, 0); if (!stub_00a654c8(b, *(u64*)&i)) return -21; b->m_12 &= ~(1 << k); } }
// as ._Z1fP2Bt 00a656a0
