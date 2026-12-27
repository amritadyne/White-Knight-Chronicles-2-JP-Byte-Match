#include "wkc2.h"
extern "C" { extern int g_0141c3d0_[]; extern void* g_014324a8_[]; extern const char* g_014324b0_[]; void fn_00ab5c10(void*, const char*, int, const char*, ...); }
struct Fh { int m_0; u8 m_4, m_5, m_6, m_7, m_8; char z[623]; int m_632; char y[36]; int m_672, m_676; }; struct Gg { int m_0; Fh* m_4; int m_8; }; extern "C" { extern Gg g_0153d1d0_; void fn_00ab0ad0(Fh*); void fn_00ab2bcc(Fh*, int); }
static void __attribute__((noinline)) stub_00ab2900(Fh*) { __asm__ volatile ("" : : : "memory"); }
static void __attribute__((noinline)) stub_00ab22f0(Fh*, int, int, void*, int, int) { __asm__ volatile ("" : : : "memory"); }
void f(int k) { Fh* p; if (k < 0 || k > g_0153d1d0_.m_8 - 1 || !(p = &g_0153d1d0_.m_4[k])->m_4 || p->m_7 == 1) { if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/fileslot.c", 237, "'%s%s' unknown file handle ID (%d)\n", g_014324b0_[0], "Close", k); return; } p->m_7 = 1; fn_00ab0ad0(p); if (p->m_632 == 0) { p->m_8 = 1; p->m_672 = 0; p->m_676 = 0; stub_00ab22f0(p, 1, 5, 0, 0, 0); } else { stub_00ab22f0(p, 1, 5, 0, 0, 0); fn_00ab2bcc(p, 1); stub_00ab2900(p); } }
// as ._Z1fi 00ab2c48
