extern "C" void stub_any();
#include "wkc2.h"
typedef unsigned long long u64;
static inline int sc1(u64 a1, int k) { register u64 p1 __asm__("3") = a1; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
static inline int sc2(u64 a1, u64 a2, int k) { register u64 p1 __asm__("3") = a1; register u64 p2 __asm__("4") = a2; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
struct G_00b7a220 { int x[2]; u32 m; int y; u64 t; char z[2192]; u64 b; }; extern G_00b7a220 g __asm__("lbl_01551208");
static inline u64 g0() { sc2(g.m, 0, 102); u64 r = g.t; sc1(g.m, 104); return r; }
u64 f_00b7a220() { u64 r = g0(); return r - g.b; }
// as ._Z10f_00b7a220v 00b7a220
