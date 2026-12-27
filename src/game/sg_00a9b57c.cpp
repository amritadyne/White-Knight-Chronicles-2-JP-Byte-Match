#include "wkc2.h"
extern int g_0141b690_[]; extern void *g_0143156c_[], *g_01431570_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);
struct Sq_00a9b57c { char z[56]; int (*m_56)(Sq_00a9b57c*); char z1[16]; int m_76; char z2[5]; u8 m_85; }; extern "C" { static int __attribute__((noinline)) stub_00a9a2cc(void*, Sq_00a9b57c*, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
void f_00a9b57c(void* c, Sq_00a9b57c* s, int t) { int i = 0; while (s->m_85 == 0 && s->m_76 <= 0 && s->m_56(s) > 0 && i != 16384) { if (!stub_00a9a2cc(c, s, 1)) return; i++; } if (i >= 16384) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxseq.c", 2072, "infinity loop !!!\n"); s->m_85 = 1; } else if (s->m_56(s) > 0) s->m_76 -= t; else s->m_85 = 1; }
// as ._Z10f_00a9b57cPvP11Sq_00a9b57ci 00a9b57c
