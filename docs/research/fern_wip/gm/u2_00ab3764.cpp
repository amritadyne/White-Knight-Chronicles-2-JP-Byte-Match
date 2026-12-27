#include "wkc2.h"
extern "C" { extern int g_0141c3d0_[]; extern void* g_014324a8_[]; extern const char* g_014324b0_[]; void fn_00ab5c10(void*, const char*, int, const char*, ...); }
struct Fh { int m_0; u8 m_4, m_5, m_6, m_7, m_8, m_9, m_10, m_11; int m_12, m_16; char z[540]; s64 m_560; char y[44]; volatile int m_612, m_616, m_620, m_624, m_628, m_632; char x[20]; s64 m_656; int m_664, m_668, m_672, m_676; }; struct Gg { int m_0; Fh* m_4; int m_8; }; extern "C" { extern Gg g_0153d1d0_; void fn_00ab404c(int, int); }
extern "C" int fn_00ab3688(int);
static void __attribute__((noinline)) stub_00aac798() { __asm__ volatile ("" : : : "memory"); }
static void __attribute__((noinline)) stub_00aac86c() { __asm__ volatile ("" : : : "memory"); }
static void __attribute__((noinline)) stub_00ab3540(int) { __asm__ volatile ("" : : : "memory"); }
int f(int k, int n) { Fh* p; if (k < 0 || k > g_0153d1d0_.m_8 - 1 || !(p = &g_0153d1d0_.m_4[k])->m_4 || p->m_7 == 1) { if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/fileslot.c", 237, "'%s%s' unknown file handle ID (%d)\n", g_014324b0_[0], "StrIncPtr", k); return 0; } if (n >= fn_00ab3688(k)) n = fn_00ab3688(k); stub_00aac798(); p->m_628 = (n + p->m_628) % p->m_612; p->m_616 -= n; stub_00aac86c(); stub_00ab3540(k); return n; }
// as ._Z1fii 00ab3764
