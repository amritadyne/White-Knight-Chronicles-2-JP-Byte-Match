#include "wkc2.h"
typedef long long s64;
static inline s64 sy1(u32 k, u64 a) { register u64 r3 __asm__("3") = a; register u64 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return r3; }
static inline s64 sy2(u32 k, u64 a, u64 b) { register u64 r3 __asm__("3") = a; register u64 r4 __asm__("4") = b; register u64 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r4), "+r"(r11) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return r3; }
static inline s64 sy4(u32 k, u64 a, u64 b, u64 c, u64 d) { register u64 r3 __asm__("3") = a; register u64 r4 __asm__("4") = b; register u64 r5 __asm__("5") = c; register u64 r6 __asm__("6") = d; register u64 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r4), "+r"(r5), "+r"(r6), "+r"(r11) : : "r0", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return r3; }
struct Ps_00a9259c { char z[4608]; u32 q; u32 z1; unsigned long long p; u32 m_4624; }; extern "C" { extern Ps_00a9259c g_01537780_; void fn_01059288(u32, int); }
typedef unsigned long long u64_;
void f_00a9259c(u32 q) { if (g_01537780_.m_4624 && g_01537780_.q) fn_01059288(q, 1); if (g_01537780_.p) { sy4(138, g_01537780_.m_4624, 0, 0, 0); unsigned long long s; sy2(44, g_01537780_.p, (s64)&s); g_01537780_.p = 0; } if (g_01537780_.m_4624) { sy1(137, g_01537780_.m_4624); sy1(135, g_01537780_.m_4624); g_01537780_.m_4624 = 0; } if (g_01537780_.q) { sy2(129, g_01537780_.q, 0); g_01537780_.q = 0; } }
// as ._Z10f_00a9259cj 00a9259c
