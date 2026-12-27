#include "wkc2.h"
#define CLB "r0","r4","r5","r6","r7","r8","r9","r10","r12","lr","ctr","xer","cr0","cr1","cr5","cr6","cr7","memory"
static inline int sc1(int k, u64 a) { register u64 p1 __asm__("3") = a; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(n) : : CLB); return p1; }
static inline int sc2(int k, u64 a, u64 b) { register u64 p1 __asm__("3") = a; register u64 p2 __asm__("4") = b; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
struct Q_00aaca34 { u32 a[2]; u64 m_8; u32 m_16; }; struct R_00aaca34 { u32 a[2]; u32 m_8, m_12, m_16; }; extern "C" void fn_00ab5110(void*);
void f_00aaca34(R_00aaca34* p) { if (p) { if (p->m_16) sc1(106, p->m_16); if (p->m_12) sc1(106, p->m_12); if (p->m_8) sc1(101, p->m_8); fn_00ab5110(p); } }
// as ._Z10f_00aaca34P10R_00aaca34 00aaca34
