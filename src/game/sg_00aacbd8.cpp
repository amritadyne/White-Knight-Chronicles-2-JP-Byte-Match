#include "wkc2.h"
extern int g_0141c3d0_[]; extern void *g_014324a8_[], *g_014324b0_[]; extern "C" void fn_00ab5c10(void*, const char*, int, const char*, ...);
typedef long long s64; struct Th_00aacbd8 { u32 a, b; s64 m_8; }; extern "C" { Th_00aacbd8* fn_00ab5b38(int); int fn_0105af68(s64*, void (*)(), int, int, u32, int, const char*); void fn_00aacd28(); }
extern "C" { static void __attribute__((noinline)) stub_00aacaf8(Th_00aacbd8*) { __asm__ volatile ("" : : : "memory"); } }
Th_00aacbd8* f_00aacbd8(const char* nm, u32 fn, int pr, int sz, u32 arg) { if (sz <= 0) sz = 16384; Th_00aacbd8* h = fn_00ab5b38(16); if (h) { h->a = fn; h->b = arg; h->m_8 = -1; if (fn_0105af68(&h->m_8, fn_00aacd28, (int)h, pr, sz, 1, nm) == 0) return h; if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/fileps3.c", 428, "failed to create thread (%s)\n", nm); } else { if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/fileps3.c", 418, "can't allocate thread buffer\n"); } stub_00aacaf8(h); return 0; }
// as ._Z10f_00aacbd8PKcjiij 00aacbd8
