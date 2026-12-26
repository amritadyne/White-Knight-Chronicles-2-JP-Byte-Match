extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
static inline int sc1(u64 a1, int k) { register u64 p1 __asm__("3") = a1; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
static inline int sc2(u64 a1, u64 a2, int k) { register u64 p1 __asm__("3") = a1; register u64 p2 __asm__("4") = a2; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
struct T { u8 z[84]; u32 a, b, z2, c; };
int f(T* t) { if (!t) return 0x80410a11; if ((u32)t & 127) return 0x80410a10; int r = sc2(t->c, 0, 129); if (r) return r; r = sc1(t->b, 106); if (r) return r; r = sc1(t->a, 101); return r; }
// as ._Z1fP1T 00b75920
