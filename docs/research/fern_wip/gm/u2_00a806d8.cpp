#include "wkc2.h"
extern int g_0141b690_[]; extern void *g_0143156c_[], *g_01431570_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);
struct Nd { Nd* m_0; Nd* m_4; int m_8; };
struct Fb { Fb* m_0; int m_4, m_8; s16 m_12, m_14; }; struct Bs { Nd n; int m_12, m_16, m_20; int m_24, m_28; Fb* m_32; }; struct In { int a, b, c; }; struct Gd { int z[3]; int m_12; Fb* m_16; Bs* m_20; }; extern "C" { extern Gd g_01534b84_; }
void f(int h, In* p, int n) { Bs* s = &g_01534b84_.m_20[h]; if (g_01534b84_.m_12 < n) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxfilestr.c", 317, "empty memory stream branch\n"); return; } for (int i = n - 1; i >= 0; i--) { Fb* b = g_01534b84_.m_16; g_01534b84_.m_12--; b->m_4 = p[i].a; b->m_8 = p[i].b; b->m_12 = 0; b->m_14 = p[i].c; g_01534b84_.m_16 = b->m_0; if (b->m_4 < 0) b->m_4 = s->m_24; if (b->m_8 < 0) b->m_8 = s->m_24; b->m_0 = s->m_32; s->m_32 = b; } }
// as ._Z1fiP2Ini 00a806d8
