extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
typedef unsigned long long u64;
extern "C" { int fn_01059288(u32, int); int fn_00bcc1d0(const char*, ...); u32 fn_00b6a67c(); void* fn_00bcdf30(u32, u32); int fn_01059448(void*, int, int, int, int); }
static inline int sc2(u64 a1, u64 a2, int k) { register u64 p1 __asm__("3") = a1; register u64 p2 __asm__("4") = a2; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
extern "C" { static __attribute__((noinline)) void stub_fn_00b30ee8(int a) { __asm__ volatile ("" : : "r"(a) : "memory"); stub_any(); } }
struct G_00b317e8 { void* s; int x[7]; bool in; }; extern G_00b317e8 g __asm__("lbl_01550c28");
void f_00b317e8() { if (g.in) return; g.in = true; u32 n = fn_00b6a67c(); int r = sc2(4, 0, 169); if (r) fn_00bcc1d0("sys_spu_initialize(%d, %d) failed : %d\n", 4, 0, r); g.s = fn_00bcdf30(128, 4096); r = fn_01059448(g.s, 4, 250, n - 10, 0); if (r) fn_00bcc1d0("cellSpursInitialize() failed : %d\n", r); stub_fn_00b30ee8(n - 3); }
// as ._Z10f_00b317e8v 00b317e8
