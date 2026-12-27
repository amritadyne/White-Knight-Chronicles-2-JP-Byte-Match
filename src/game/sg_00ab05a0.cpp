#include "wkc2.h"
struct St_00ab05a0 { long long z[7]; }; struct Pr_00ab05a0 { char z[28]; char m_28[4]; }; extern int g_0141c3d0_[]; extern "C" { int fn_010589a8(const char*, St_00ab05a0*); void fn_00ab5b60(const char*, ...); int fn_00ab5060(); }
extern "C" { static void __attribute__((noinline)) stub_00aac7c8() { __asm__ volatile ("" : : : "memory"); } }
static inline void us(unsigned long long a) { register unsigned long long r3 __asm__("3") = a; register u32 r11 __asm__("11") = 141; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); }
int f_00ab05a0(Pr_00ab05a0* q) { const char* p = q->m_28; St_00ab05a0 t; int w = 1; for (; stub_00aac7c8(), fn_010589a8(p, &t) != 0; w = 0) { if (fn_00ab5060()) return 0; if (w && (g_0141c3d0_[0] & 4)) fn_00ab5b60("waiting for device mounting... (%s)\n", p); us(500000); } if (!w && (g_0141c3d0_[0] & 4)) fn_00ab5b60("device ready (%s)\n", p); return 0; }
// as ._Z10f_00ab05a0P11Pr_00ab05a0 00ab05a0
