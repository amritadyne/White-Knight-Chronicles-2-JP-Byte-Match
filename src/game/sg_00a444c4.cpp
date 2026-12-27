#include "wkc2.h"
typedef long long s64; typedef unsigned long long u64;
static inline int sy2(u32 k, u64 a, u64 b) { register u64 r3 __asm__("3") = a; register u64 r4 __asm__("4") = b; register u64 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r4), "+r"(r11) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return (int)r3; }
static inline int sy1(u32 k, u64 a) { register u64 r3 __asm__("3") = a; register u64 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11) : : "r4", "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return (int)r3; }
extern "C" s64 fn_0105b0a8(); struct Tm_00a444c4 { s64 m_0; }; struct T2_00a444c4 { s64 a; };
struct T8_00a444c4 { u32 m_0; u32 m_4; };
u32 f_00a444c4(T8_00a444c4& p) { if (!&p) return 2; s64 t = fn_0105b0a8(); s64 q = t / 1000000; p.m_0 = q; p.m_4 = t % 1000000; return 0; }
// as ._Z10f_00a444c4R11T8_00a444c4 00a444c4
