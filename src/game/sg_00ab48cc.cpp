#include "wkc2.h"
extern "C" { extern int g_0141c3d0_[]; extern void* g_014324a8_[]; extern const char* g_014324b0_[]; void fn_00ab5c10(void*, const char*, int, const char*, ...); }
struct Fh_00ab48cc { int m_0; u8 m_4, m_5, m_6, m_7, m_8, m_9, m_10, m_11; int m_12, m_16; char z[540]; s64 m_560; char y[44]; int m_612, m_616, m_620, m_624, m_628, m_632; char x[20]; s64 m_656; int m_664, m_668, m_672, m_676; }; struct Gg_00ab48cc { int m_0; Fh_00ab48cc* m_4; int m_8; }; extern "C" { extern Gg_00ab48cc g_0153d1d0_; static void __attribute__((noinline)) stub_00ab404c(int, int) { __asm__ volatile ("" : : : "memory"); } }
extern "C" { int fn_00aab7ac(); int fn_00aab64c(); }
extern "C" { static s64 __attribute__((noinline)) stub_00ab2484(Fh_00ab48cc*, void*, int, int) { s64 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
static inline Fh_00ab48cc* gt(int k) { if (k >= 0 && k <= g_0153d1d0_.m_8 - 1) { Fh_00ab48cc* p = &g_0153d1d0_.m_4[k]; if (p->m_4 && p->m_7 != 1) return p; } if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/fileslot.c", 237, "'%s%s' unknown file handle ID (%d)\n", g_014324b0_[0], "ReadEx", k); return 0; }
int f_00ab48cc(int k, void* d, int n, int m) { Fh_00ab48cc* p = gt(k); if (!p) return -1; m |= fn_00aab7ac(); m &= ~fn_00aab64c(); stub_00ab404c(k, 1); int r = stub_00ab2484(p, d, n, m); if (!(m & 0x10000)) { stub_00ab404c(p->m_0, 1); if (p->m_656 < 0) r = p->m_656; } return r; }
// as ._Z10f_00ab48cciPvii 00ab48cc
