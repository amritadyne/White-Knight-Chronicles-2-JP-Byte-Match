#include "wkc2.h"
extern "C" { extern int g_0141c3d0_[]; extern void* g_014324a8_[]; extern const char* g_014324b0_[]; void fn_00ab5c10(void*, const char*, int, const char*, ...); }
struct Fh_00ab3f0c { int m_0; u8 m_4, m_5, m_6, m_7, m_8, m_9, m_10, m_11; int m_12, m_16; char z[540]; s64 m_560; char y[44]; int m_612, m_616, m_620, m_624, m_628, m_632; char x[20]; s64 m_656; int m_664, m_668, m_672, m_676; }; struct Gg_00ab3f0c { int m_0; Fh_00ab3f0c* m_4; int m_8; }; extern "C" { extern Gg_00ab3f0c g_0153d1d0_; void fn_00ab404c(int, int); }
extern "C" { static int __attribute__((noinline)) stub_00ab15b0(Fh_00ab3f0c*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
int f_00ab3f0c(int k) { Fh_00ab3f0c* p; if (k < 0 || k > g_0153d1d0_.m_8 - 1 || !(p = &g_0153d1d0_.m_4[k])->m_4 || p->m_7 == 1) {  return 0; } int r = 1; if (p->m_632 > 0) r = 3; if (p->m_5) r |= 4; if (p->m_616 > 0) r |= 8; if (p->m_6 && stub_00ab15b0(p) && !p->m_632 && (p->m_16 != 1 || p->m_616 <= 0)) r |= 16; if (p->m_9) r |= 32; if (p->m_10) r |= 64; return r; }
// as ._Z10f_00ab3f0ci 00ab3f0c
