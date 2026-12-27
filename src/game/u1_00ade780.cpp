extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
static inline int sc2(u64 a0, u64 a1, int k) { register u64 p0 __asm__("3") = a0; register u64 p1 __asm__("4") = a1; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(p1), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; }
s64 f_00ade780() { s64 s, n; sc2((u32)&s, (u32)&n, 145); return s * 1000000000 + n; }
// as ._Z10f_00ade780v 00ade780
