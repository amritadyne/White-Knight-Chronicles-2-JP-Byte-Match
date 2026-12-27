#include "wkc2.h"
extern int g_0141b690_[]; extern void *g_0143156c_[], *g_01431570_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);
struct Vc { int a, b, c, d; }; struct Gc { int z[3]; Vc m_12[40]; }; extern "C" { extern Gc g_01539b38_; }
static inline bool in(int v) { return v >= g_01539b38_.m_12[0].a && v <= g_01539b38_.m_12[0].b; }
void f(int k, int x, int a, int b) { if ((u32)k > 31 || x != 0 || a > b || a + g_01539b38_.m_12[0].a < g_01539b38_.m_12[0].a || a + g_01539b38_.m_12[0].a > g_01539b38_.m_12[0].b || b + g_01539b38_.m_12[0].a < g_01539b38_.m_12[0].a || b + g_01539b38_.m_12[0].a > g_01539b38_.m_12[0].b) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxvo.c", 178, "invalid category range (%d,%d,%d,%d)\n", k, x, a, b); return; } int s = a + g_01539b38_.m_12[0].a, t = b + g_01539b38_.m_12[0].a; g_01539b38_.m_12[k + 8].a = s; g_01539b38_.m_12[k + 8].b = t; g_01539b38_.m_12[k + 8].c = t - s + 1; g_01539b38_.m_12[k + 8].d = s; }
// as ._Z1fiiii 00aa7eac
