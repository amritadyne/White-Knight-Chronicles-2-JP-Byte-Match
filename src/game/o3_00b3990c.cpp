extern "C" void stub_any();
#include "wkc2.h"
extern "C" { static __attribute__((noinline)) int stub_fn_00b3970c(u32 a0, void* a1, u32 a2) { __asm__ volatile ("" : : "r"(a0), "r"(a1), "r"(a2) : "memory"); return 0; } }
struct T_00b3990c { u8 a, b; bool c; u8 d; u32 h; int y; void* p; u32 n; };
void f_00b3990c(T_00b3990c* t) { if (!t->c || t->p == 0) __asm__ volatile ("tw 31,1,1"); stub_fn_00b3970c(t->h + 8, t->p, t->n); t->p = 0; t->c = false; }
// as ._Z10f_00b3990cP10T_00b3990c 00b3990c
