#include "wkc2.h"
extern "C" { int fn_00bcc1d0(const char*, ...); void* fn_00bcdf30(u32, u32); int fn_01059448(void*, void*, int, int, u64); }
static inline int sc2(u64 a, u64 b, int k) { register u64 p1 __asm__("3") = a; register u64 p2 __asm__("4") = b; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
extern void* g_01550c28_;
void f_00b31258(int a, int b, void* x, int y, int z) { int r = sc2((u16)a, (u16)b, 169); if (r) fn_00bcc1d0("sys_spu_initialize(%d, %d) failed : %d\n", a, b, r); g_01550c28_ = (void*)fn_00bcdf30(128, 4096); r = fn_01059448((void*)g_01550c28_, x, y, z, 0); if (r) fn_00bcc1d0("cellSpursInitialize() failed : %d\n", r); }
// as ._Z10f_00b31258iiPvii 00b31258
