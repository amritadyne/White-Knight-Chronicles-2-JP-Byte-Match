#include "wkc2.h"
struct Sl; int fn_z(); struct Sl { int m_0; u8 m_4, a, b, m_7, m_8; char z[663]; int m_672; int m_676; }; struct Gs { int z; Sl* m_4; int m_8; }; extern Gs g_0153d1d0_; extern int g_0141c3d0_[], x_; extern void *g_014324a8_[], *g_014324b0_[]; extern "C" { void fn_00ab5c10(void*, const char*, int, const char*, ...); void fn_00ab22f0(Sl*, int, int, int, int, int); }
static void __attribute__((noinline)) stub_00ab0ad0(Sl*) { __asm__ volatile ("" : : : "memory"); }
static void __attribute__((noinline)) stub_00ab22f0(Sl*, int, int, int, int, int) { __asm__ volatile ("" : : : "memory"); }
void f(int n, int a, int b) { Sl* s; if (n < 0 || n > g_0153d1d0_.m_8 - 1 || !(s = &g_0153d1d0_.m_4[n])->m_4 || s->m_7 == 1) { if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/fileslot.c", 237, "'%s%s' unknown file handle ID (%d)\n", g_014324b0_[0], "CloseAsync", n); return; } s->m_7 = 1; s->m_8 = 1; s->m_672 = a; s->m_676 = b; stub_00ab0ad0(s); stub_00ab22f0(s, 1, 5, 0, 0, 0); }
// as ._Z1fiii 00ab4f48
