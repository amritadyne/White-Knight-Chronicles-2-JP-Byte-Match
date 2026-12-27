#include "wkc2.h"
struct Gt { int m_0; int m_4; }; extern "C" { extern Gt g_01533e90_; }
static int __attribute__((noinline)) stub_00a3d614(u32, int*, u64, u32) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
struct Pq { int a, b; };
int f(int* o, Pq v, u32 p) { *o = 0; if (!g_01533e90_.m_0) return 5; return stub_00a3d614(g_01533e90_.m_4, o, *(u64*)&v, p); }
// as ._Z1fPi2Pqj 00a3d774
