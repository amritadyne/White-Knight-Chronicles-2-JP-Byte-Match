extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
static inline void slp(int n) { register u64 p1 __asm__("3") = n; register u64 k __asm__("11") = 141; __asm__ volatile ("sc" : "+r"(p1), "+r"(k) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); }
extern "C" { static __attribute__((noinline)) void stub_fn_00ae33f8(void* a0) { __asm__ volatile("" : : "r"(a0) : "memory"); stub_any(); } }
struct Lb_00ae3450 { volatile u32 p, g, r; }; extern "C" { void fn_00ae34d0(void*, u32); Lb_00ae3450* fn_01058d68(); }
void f_00ae3450(void* c, u32 v) { fn_00ae34d0(c, v); stub_fn_00ae33f8(c); Lb_00ae3450* l = fn_01058d68(); while (*(volatile u32*)&l->r != v) slp(30); }
// as ._Z10f_00ae3450Pvj 00ae3450
