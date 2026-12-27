#include "wkc2.h"
#define CLB "r0","r4","r5","r6","r7","r8","r9","r10","r12","lr","ctr","xer","cr0","cr1","cr5","cr6","cr7","memory"
static inline int sc1(int k, u64 a) { register u64 p1 __asm__("3") = a; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(n) : : CLB); return p1; }
static inline int sc2(int k, u64 a, u64 b) { register u64 p1 __asm__("3") = a; register u64 p2 __asm__("4") = b; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
struct Tm_00aaee4c { u32 a; int m_4, m_8, m_12; }; struct Fq_00aaee4c { Tm_00aaee4c* m_0; u32 m_4, m_8, m_12, m_16; u32 z20; u32 z24; int m_28, m_32; }; extern "C" void fn_00ab5110(void*);
void f_00aaee4c(Fq_00aaee4c* p) { Tm_00aaee4c* t = 0; if (p && p->m_32 >= 0) t = &p->m_0[p->m_32]; t->m_4 = (t->m_4 + 1) % p->m_28; t->m_12++; sc1(108, p->m_12); sc1(104, p->m_8); }
// as ._Z10f_00aaee4cP11Fq_00aaee4c 00aaee4c
