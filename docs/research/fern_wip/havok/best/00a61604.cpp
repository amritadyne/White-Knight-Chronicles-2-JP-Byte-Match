#include "wkc2.h"
struct Rt { void* a; int b; }; struct Qp { int a, b; };
static int __attribute__((noinline)) stub_x(int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static Rt __attribute__((noinline)) stub_00a614b8(void*, int) { Rt r; __asm__ volatile ("" : "=m"(r) : : "memory"); return r; }
Rt f(void* x, Qp p) { return stub_00a614b8(x, p.a + 1); }
// as ._Z1fPv2Qp 00a61604
