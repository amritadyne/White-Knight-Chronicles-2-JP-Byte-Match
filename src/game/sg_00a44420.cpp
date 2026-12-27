#include "wkc2.h"
typedef long long s64; typedef unsigned long long u64;
static inline int sy2(u32 k, u64 a, u64 b) { register u64 r3 __asm__("3") = a; register u64 r4 __asm__("4") = b; register u64 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r4), "+r"(r11) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return (int)r3; }
static inline int sy1(u32 k, u64 a) { register u64 r3 __asm__("3") = a; register u64 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11) : : "r4", "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return (int)r3; }
extern "C" s64 fn_0105b0a8(); struct Tm_00a44420 { s64 m_0; }; struct T2_00a44420 { s64 a; };
struct T8_00a44420 { u32 m_0; u32 m_4; };
u32 f_00a44420(T8_00a44420* p, int* o) { s64 t = fn_0105b0a8(); int d = (int)((t - (s64)((u64)p->m_0 * 1000000 + p->m_4)) / 1000000LL); *o = d; if (d < 0) *o = 0; return 0; }
// as ._Z10f_00a44420P11T8_00a44420Pi 00a44420
