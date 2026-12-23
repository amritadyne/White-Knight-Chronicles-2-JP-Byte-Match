extern "C" void stub_any();
#include "wkc2.h"
struct E { char x[76]; };
extern "C" { static __attribute__((noinline)) int fn_00b2d138(E* a) { __asm__ volatile ("" : : "r"(a) : "memory"); return 0; } }
void f(void* t, E* e, u32 n) { for (u32 i = 0; i < n; ++i, ++e) fn_00b2d138(e); }
// as ._Z1fPvP1Ej 00b2d46c
