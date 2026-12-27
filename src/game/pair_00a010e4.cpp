#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_00a00da8(void* p0) { __asm__ volatile ("" : : "r"(p0)); } } struct P2 { int a, b; }; extern "C" void fn_009c1878(void*, P2); struct S { char p[28]; int a, b; };
extern "C" void fn_00a010e4(S* s, void* a) { stub_00a00da8(s); P2 p; p.a = s->a; p.b = s->b; fn_009c1878(a, p); }
