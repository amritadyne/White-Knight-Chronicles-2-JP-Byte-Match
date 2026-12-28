#include "wkc2.h"
struct T14 { int a[14]; }; struct Gt { int m_0; void* m_4; void (*m_8)(u64, u32); int m_12; T14 m_16; int y0[2]; char m_80[548]; int m_628; }; extern "C" { extern Gt g_01533e90_; }
static u32 __attribute__((noinline)) stub_00a3d134(void*, int*, u64*, int*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f() { u32 r = 5; if (g_01533e90_.m_0) { int c = 0, n = 0; u64 v; do { r = stub_00a3d134(g_01533e90_.m_4, &n, &v, &c); if (r || !n) break; if (g_01533e90_.m_8) g_01533e90_.m_8(v, c); } while (n); } return r; }
// as ._Z1fv 00a3d21c
