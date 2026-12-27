#include "wkc2.h"
typedef long long s64;
static inline s64 sy1(u32 k, u64 a) { register u64 r3 __asm__("3") = a; register u64 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return r3; }
static inline s64 sy2(u32 k, u64 a, u64 b) { register u64 r3 __asm__("3") = a; register u64 r4 __asm__("4") = b; register u64 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r4), "+r"(r11) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return r3; }
static inline s64 sy4(u32 k, u64 a, u64 b, u64 c, u64 d) { register u64 r3 __asm__("3") = a; register u64 r4 __asm__("4") = b; register u64 r5 __asm__("5") = c; register u64 r6 __asm__("6") = d; register u64 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r4), "+r"(r5), "+r"(r6), "+r"(r11) : : "r0", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return r3; }
struct Mt_00a41030 { u8 m_0; int m_4; u32 m_8; int m_12; u32* m_16; };
struct At_00a41030 { u32 a, b, c, d; u64 e; int f; int g; char n[8]; };
extern "C" int fn_00a40024(u32**, int);
u32 f_00a41030(Mt_00a41030* m) { if (!m) return 2; m->m_16 = 0; if (fn_00a40024(&m->m_16, 4)) return 100; At_00a41030 a; a.a = 2; a.b = 32; a.c = 512; a.d = 8192; a.e = 0; a.f = 0; a.n[0] = 0; return (int)sy2(100, (u32)m->m_16, (u32)&a) ? 900 : 0; }
// as ._Z10f_00a41030P11Mt_00a41030 00a41030
