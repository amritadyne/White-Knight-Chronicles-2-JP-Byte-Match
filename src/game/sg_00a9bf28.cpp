#include "wkc2.h"
extern int g_0141b690_[]; extern void *g_0143156c_[], *g_01431570_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);
struct Sq_00a9bf28 { char z[52]; int (*m_52)(Sq_00a9bf28*); int (*m_56)(Sq_00a9bf28*); int z0; int m_64, z1; int m_72; int m_76; float m_80; char z2; u8 m_85; };
static inline int vl(Sq_00a9bf28* s) { int v = 0; int c; do { c = s->m_52(s); v = (v << 7) | (c & 127); } while (c & 128); return v; }
static inline void av(Sq_00a9bf28* s) { int v = vl(s); if (v > 0) s->m_76 = (int)((float)v * s->m_80) + s->m_76; }
extern "C" { static int __attribute__((noinline)) stub_00a99098(void*, Sq_00a9bf28*, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
void f_00a9bf28(void* c, Sq_00a9bf28* s, int t) { if (s->m_64 == s->m_72) av(s); int i = 0; while (s->m_85 == 0 && s->m_76 <= 0 && s->m_56(s) > 0 && i != 16384) { if (!stub_00a99098(c, s, 1)) return; if (!s->m_85) av(s); i++; } if (i >= 16384) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxseq.c", 2516, "infinity loop !!!\n"); s->m_85 = 1; } else if (s->m_56(s) > 0) s->m_76 -= t; else s->m_85 = 1; }
// as ._Z10f_00a9bf28PvP11Sq_00a9bf28i 00a9bf28
