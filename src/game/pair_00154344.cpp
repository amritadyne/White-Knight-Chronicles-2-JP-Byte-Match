#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_001542e8(u32 p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } } struct A { int a; u32 b; }; extern "C" void fn_0105b1a8(u64); extern "C" void fn_00154344(u64 a) { A* p = (A*)&a; stub_001542e8(p->b, p->a); fn_0105b1a8(0); }
