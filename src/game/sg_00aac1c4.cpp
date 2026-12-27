#include "wkc2.h"
struct Dv_00aac1c4 { int m_0; char z[596]; }; struct Gd_00aac1c4 { char z[8]; Dv_00aac1c4 m_8[16]; u8 m_9608[16]; };Gd_00aac1c4 g_0153abe0_ = {{1}};
extern "C" { static void __attribute__((noinline)) stub_00aac0d0(int) { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static int __attribute__((noinline)) stub_00aabb8c(int, const char*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } void fn_00bc80a0(void*, int, u32); }
void f_00aac1c4(u32 i) { if (i <= 15) if (stub_00aabb8c(i, 0)) { stub_00aac0d0(i); fn_00bc80a0(&g_0153abe0_.m_8[i], 0, 600); g_0153abe0_.m_8[i].m_0 = -1; g_0153abe0_.m_9608[i] = 0; } }
// as ._Z10f_00aac1c4j 00aac1c4
