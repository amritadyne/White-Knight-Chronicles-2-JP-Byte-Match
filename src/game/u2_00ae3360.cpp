extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
static inline void slp(int n) { register u64 p1 __asm__("3") = n; register u64 k __asm__("11") = 141; __asm__ volatile ("sc" : "+r"(p1), "+r"(k) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); }
struct Lb_00ae3360 { volatile u32 p, g, r; }; extern "C" { void fn_00ae3564(void*, u32); Lb_00ae3360* fn_01058d68(); void* fn_01058d08(); void* fn_01058d28(); void fn_01058d48(void*, void*); }
void f_00ae3360(void* c) { fn_00ae3564(c, 4096); __asm__ volatile("sync"); Lb_00ae3360* l = fn_01058d68(); l->p = 4096; while (*(volatile u32*)&l->g != 4096) slp(30); void* a = fn_01058d08(); void* b = fn_01058d28(); fn_01058d48(a, b); }
// as ._Z10f_00ae3360Pv 00ae3360
