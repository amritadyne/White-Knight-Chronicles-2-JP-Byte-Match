extern "C" void stub_any();
#include "wkc2.h"
struct E_00b2d46c { char x[76]; };
extern "C" { static __attribute__((noinline)) int stub_fn_00b2d138(E_00b2d46c* a) { __asm__ volatile ("" : : "r"(a) : "memory"); return 0; } }
void f_00b2d46c(void* t, E_00b2d46c* e, u32 n) { for (u32 i = 0; i < n; ++i, ++e) stub_fn_00b2d138(e); }
// as ._Z10f_00b2d46cPvP10E_00b2d46cj 00b2d46c
