#include "wkc2.h"
extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern u32 g_01431570_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);
extern "C" { void fn_00aa47f0(void*); }
static inline void sc1(int k, u32 a) { register u32 r3 __asm__("3") = a; register u32 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); }
struct Wm_00a9064c { u32 m_0, m_4; }; struct Wt_00a9064c { unsigned long long m_0; };
static inline void sj(unsigned long long t, u32 v) { register unsigned long long r3 __asm__("3") = t; register u32 r4 __asm__("4") = v; register u32 r11 __asm__("11") = 44; __asm__ volatile ("sc" : "+r"(r3), "+r"(r4), "+r"(r11) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); }
void f_00a9064c(Wt_00a9064c* p) { if (p) { if (p->m_0) sj(p->m_0, 0); fn_00aa47f0(p); } }
// as ._Z10f_00a9064cP11Wt_00a9064c 00a9064c
