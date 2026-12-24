extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
static inline int sc1(u64 a1, int k) { register u64 p1 __asm__("3") = a1; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
static inline int sc2(u64 a1, u64 a2, int k) { register u64 p1 __asm__("3") = a1; register u64 p2 __asm__("4") = a2; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
struct Gg_00b7a270 { u32 z0; u32 cv, mx, z1; s64 n16; u64 m24; bool b32; char z2[2216-33]; s64 n2216; inline s64 get() { sc2(mx, 0, 102); s64 r = n16; sc1(mx, 104); return r; } inline void wait() { sc2(mx, 0, 102); sc2(cv, 0, 107); sc1(mx, 104); } };
Gg_00b7a270 g __asm__("lbl_01551208");
void f_00b7a270() { s64 a = g.get(); s64 b; if ((u64)(a - g.n2216) < g.m24) { do { g.wait(); sc1(30, 141); b = g.get(); } while ((u64)(b - g.n2216) < g.m24); } else { if (!g.b32) { g.n2216 = a; return; } while (a == (b = g.get())) g.wait(); } g.n2216 = b; }
// as ._Z10f_00b7a270v 00b7a270
