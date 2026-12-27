#include "wkc2.h"
struct Ee_00aaec08 { int m_0, m_4, m_8; volatile int m_12; }; struct Qq_00aaec08 { Ee_00aaec08* m_0; int m_4; u32 m_8, m_12, m_16; int m_20, m_24; int m_28; int m_32; };
static inline int sc2(int k, u32 a) { register unsigned long long r3 __asm__("3") = a; register unsigned long long r4 __asm__("4") = 0; register unsigned long long r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r4), "+r"(r11) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return (int)r3; }
void* f_00aaec08(Qq_00aaec08& q, int i) { if (!&q || i < 0 || q.m_4 <= i) return 0; Ee_00aaec08* e = &q.m_0[i]; if (!e) return 0; sc2(102, q.m_8); while (e->m_12 >= q.m_28) sc2(107, q.m_16); q.m_32 = i; return (void*)(e->m_0 + e->m_4 * q.m_24); }
// as ._Z10f_00aaec08R11Qq_00aaec08i 00aaec08
