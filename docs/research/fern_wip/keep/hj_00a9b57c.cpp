#include "wkc2.h"
extern int g_0141b690_[]; extern void *g_0143156c_[], *g_01431570_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);
struct Sq { char z[56]; int (*m_56)(Sq*); char y[16]; int m_76; char x[5]; u8 m_85; }; static int __attribute__((noinline)) stub_00a9a2cc(void*, Sq*, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
void f(void* p, Sq* s, int n) { int i = 0; while (!s->m_85 && s->m_76 <= 0 && s->m_56(s) <= 0) { i++; if (i == 16385) break; if (!stub_00a9a2cc(p, s, 1)) return; } if (i >= 16384) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxseq.c", 2072, "infinity loop !!!\n"); s->m_85 = 1; return; } if (s->m_56(s) > 0) { s->m_76 -= n; return; } s->m_85 = 1; }
// as ._Z1fPvP2Sqi 00a9b57c
