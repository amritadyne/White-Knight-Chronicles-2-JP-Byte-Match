#include "wkc2.h"
enum R { R0, R1 }; struct S { void* a; void* b; int z[3]; int n; int y; u32 x : 3; bool f : 1; u32 w : 28; }; extern "C" void fn_00bccc40(void*, void*, int); extern "C" { static void __attribute__((noinline)) stub_00993ae4(S* p0) { __asm__ volatile ("" : : "r"(p0)); } } 
extern "C" R fn_00993d10(S* s) { int n = --s->n; if (n > 0) return R0; if (!s->f && n == 0) return R0; if (s->a) fn_00bccc40(s->a, s->b, 1); stub_00993ae4(s); return R1; }
