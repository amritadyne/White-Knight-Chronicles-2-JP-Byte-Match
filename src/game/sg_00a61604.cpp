#include "wkc2.h"
struct Rt_00a61604 { void* a; int b; }; struct Qp_00a61604 { int a, b; };
extern "C" { static int __attribute__((noinline)) stub_x(int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static Rt_00a61604 __attribute__((noinline)) stub_00a614b8(void*, u32) { Rt_00a61604 r; __asm__ volatile ("" : "=m"(r) : : "memory"); return r; } }
Rt_00a61604 f_00a61604(void* x, Qp_00a61604 p) { return stub_00a614b8(x, p.a + 1); }
// as ._Z10f_00a61604Pv11Qp_00a61604 00a61604
