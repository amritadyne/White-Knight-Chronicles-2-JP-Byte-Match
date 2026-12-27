#include "wkc2.h"
static inline int sc1(int k, u64 a) { register u64 p1 __asm__("3") = a; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(n) : : "r0", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
static inline int sc2(int k, u64 a, u64 b) { register u64 p1 __asm__("3") = a; register u64 p2 __asm__("4") = b; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
struct Tm { u32 a; int m_4, m_8, m_12; }; struct Fq { Tm* m_0; u32 m_4, m_8, m_12, m_16; u32 z20; u32 z24; int m_28, m_32; }; extern "C" void fn_00ab5110(void*);
void f(Fq* p) { if (p) { if (p->m_8) sc1(106, p->m_8); if (p->m_4) sc1(101, p->m_4); p->m_4 = 0; p->m_12 = 0; p->m_0 = 0; p->m_8 = 0; } }
// as ._Z1fP2Fq 00aac898
