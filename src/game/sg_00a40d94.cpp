#include "wkc2.h"
typedef long long s64; typedef unsigned long long u64;
static inline int sy2(u32 k, u64 a, u64 b) { register u64 r3 __asm__("3") = a; register u64 r4 __asm__("4") = b; register u64 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r4), "+r"(r11) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return (int)r3; }
static inline int sy1(u32 k, u64 a) { register u64 r3 __asm__("3") = a; register u64 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11) : : "r4", "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return (int)r3; }
struct Mm_00a40d94 { int z[4]; u32* m_16; };
u32 f_00a40d94(Mm_00a40d94& p) { if (&p) { u32* q = p.m_16; if (q) return sy2(102, *q, 0) ? 900 : 0; } return 2; }
// as ._Z10f_00a40d94R11Mm_00a40d94 00a40d94
