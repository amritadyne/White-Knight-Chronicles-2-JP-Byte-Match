extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
extern "C" { bool fn_00c5f334(void*); }
extern "C" { static __attribute__((noinline)) void stub_fn_00ad4fac(void* a, void (*b)(), u8 c) { __asm__ volatile("" : : "r"(a), "r"(b), "r"(c) : "memory"); stub_any(); } }
extern "C" void fn_00acf438();
void f_00ad5300(void* p, u8 x) { if (likely(fn_00c5f334(p))) stub_fn_00ad4fac(p, fn_00acf438, (u8)x); }
// as ._Z10f_00ad5300Pvh 00ad5300
