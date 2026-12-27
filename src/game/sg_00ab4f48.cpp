#include "wkc2.h"
struct Sl_00ab4f48; int fn_z(); struct Sl_00ab4f48 { int m_0; u8 m_4, a, b, m_7, m_8; char z[663]; int m_672; int m_676; }; struct Gs_00ab4f48 { int z; Sl_00ab4f48* m_4; int m_8; }; extern Gs_00ab4f48 g_0153d1d0_; extern int g_0141c3d0_[], x_; extern void *g_014324a8_[], *g_014324b0_[]; extern "C" { void fn_00ab5c10(void*, const char*, int, const char*, ...);  }
extern "C" void  fn_00ab0ad0(Sl_00ab4f48*);
extern "C" { static void __attribute__((noinline)) stub_00ab22f0(Sl_00ab4f48*, int, int, int, int, int) { __asm__ volatile ("" : : : "memory"); } }
void f_00ab4f48(int n, int a, int b) { Sl_00ab4f48* s; if (n < 0 || n > g_0153d1d0_.m_8 - 1 || !(s = &g_0153d1d0_.m_4[n])->m_4 || s->m_7 == 1) { if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/fileslot.c", 237, "'%s%s' unknown file handle ID (%d)\n", g_014324b0_[0], "CloseAsync", n); return; } s->m_7 = 1; s->m_8 = 1; s->m_672 = a; s->m_676 = b; fn_00ab0ad0(s); stub_00ab22f0(s, 1, 5, 0, 0, 0); }
// as ._Z10f_00ab4f48iii 00ab4f48
