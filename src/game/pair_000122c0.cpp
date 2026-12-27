#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_00012240(void* p0) { __asm__ volatile ("" : : "r"(p0)); } } struct E { char p[93956]; }; struct S { E e[2]; };
extern "C" void fn_000122c0(S* s) { for (u64 i = 0; i < 2; i++) stub_00012240(&s->e[i]); }
