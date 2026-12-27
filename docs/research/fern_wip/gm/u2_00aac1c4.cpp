#include "wkc2.h"
struct Dv { int m_0; char z[596]; }; struct Gd { char z[8]; Dv m_8[16]; u8 m_9608[16]; };Gd g_0153abe0_ = {{1}};
static void __attribute__((noinline)) stub_00aac0d0(int) { __asm__ volatile ("" : : : "memory"); }
extern "C" { int fn_00aabb8c(int, const char*); void fn_00bc80a0(void*, int, u32); }
void f(u32 i) { if (i <= 15) if (fn_00aabb8c(i, 0)) { stub_00aac0d0(i); fn_00bc80a0(&g_0153abe0_.m_8[i], 0, 600); g_0153abe0_.m_8[i].m_0 = -1; g_0153abe0_.m_9608[i] = 0; } }
// as ._Z1fj 00aac1c4
