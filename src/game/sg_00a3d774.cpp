#include "wkc2.h"
struct Gt_00a3d774 { int m_0; int m_4; }; extern "C" { extern Gt_00a3d774 g_01533e90_; }
extern "C" { static int __attribute__((noinline)) stub_00a3d614(u32, int*, u64, u32) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
struct Pq_00a3d774 { int a, b; };
int f_00a3d774(int* o, Pq_00a3d774 v, u32 p) { *o = 0; if (!g_01533e90_.m_0) return 5; return stub_00a3d614(g_01533e90_.m_4, o, *(u64*)&v, p); }
// as ._Z10f_00a3d774Pi11Pq_00a3d774j 00a3d774
