#include "wkc2.h"
typedef long long s64;
static inline s64 sy1(u32 k, u64 a) { register u64 r3 __asm__("3") = a; register u64 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return r3; }
static inline s64 sy2(u32 k, u64 a, u64 b) { register u64 r3 __asm__("3") = a; register u64 r4 __asm__("4") = b; register u64 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r4), "+r"(r11) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return r3; }
static inline s64 sy4(u32 k, u64 a, u64 b, u64 c, u64 d) { register u64 r3 __asm__("3") = a; register u64 r4 __asm__("4") = b; register u64 r5 __asm__("5") = c; register u64 r6 __asm__("6") = d; register u64 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r4), "+r"(r5), "+r"(r6), "+r"(r11) : : "r0", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return r3; }
struct Mt { u8 m_0; int m_4; u32 m_8; int m_12; u32* m_16; };
static inline u32 g(Mt* m, u8* o) { if (!m || m->m_0 != 1 || !m->m_16 || !o) return 2; *o = 0; int r = sy1(103, *m->m_16); u32 e = 0; if (r == 0) *o = 1; else e = r != (int)0x8001000a ? 900 : 0; return e; }
u32 f(Mt* m, u8* o) { return g(m, o); }
// as ._Z1fP2MtPh 00a40e04
