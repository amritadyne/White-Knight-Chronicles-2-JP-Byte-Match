#include "wkc2.h"
struct L { int a, b, c; };
struct Gq { int m_0, m_4, m_8; u32 m_12; int m_16, m_20, m_24; }; struct Vt { int (*m_0)(u32*, int, int); }; extern "C" { extern const Vt g_01354784_; void fn_00a5cf2c(); void fn_00a5ee8c(); void fn_00a5ee40(); }
static int __attribute__((noinline)) stub_00a41c3c(int, int, void (*)(), int, void (*)()) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u32 __attribute__((noinline)) stub_00a5dd7c() { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
Gq g_01534a64_;
int f(int n) { g_01354784_.m_0(&g_01534a64_.m_12, 3216, n); g_01534a64_.m_0 = 0; g_01534a64_.m_4 = 0; g_01534a64_.m_8 = 0; L* l = (L*)&g_01534a64_.m_16; l->a = 0; l->b = 0; l->c = 0; g_01534a64_.m_16 = stub_00a5dd7c(); g_01534a64_.m_20 = stub_00a5dd7c(); g_01534a64_.m_24 = stub_00a5dd7c(); u32 r = stub_00a41c3c(34, 4, fn_00a5cf2c, 1, fn_00a5ee8c); if (r == 0 || r == 1002) { r = stub_00a41c3c(32, 4, 0, 1, fn_00a5ee40); if (r == 0 || r == 1002) { r = stub_00a41c3c(33, 4, 0, 1, fn_00a5ee40); if (r == 0 || (((r) ^ (1002)) == 0)) return 0; } } return -1; }
// as ._Z1fi 00a5cdd4
