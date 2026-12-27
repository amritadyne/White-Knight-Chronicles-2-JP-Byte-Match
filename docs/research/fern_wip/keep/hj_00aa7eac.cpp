#include "wkc2.h"
extern "C" { extern int g_0141b690_[]; extern void* g_0143156c_[]; void fn_00aa5d44(void*, const char*, int, const char*, ...); void fn_00aa5b28(const char*, ...); }
struct Rg { int a, b, c, d; }; struct Gc { int z[3]; int m_12, m_16; int y[27]; struct { int h[3]; Rg r[32]; } m_128; }; extern "C" { extern Gc g_01539b38_; }
void f(int k, int x, int a, int b) { if ((u32)k > 31 || x != 0 || a > b) { er: if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxvo.c", 178, "invalid category range (%d,%d,%d,%d)\n", k, x, a, b); return; } { int lo = g_01539b38_.m_12; int s = a + lo; int hi = g_01539b38_.m_16; if (s < lo || hi < s) goto er; int t = b + lo; if (t < lo || hi < t) goto er; g_01539b38_.m_128.r[k].a = s; g_01539b38_.m_128.r[k].b = t; g_01539b38_.m_128.r[k].c = t - s + 1; g_01539b38_.m_128.r[k].d = s; } }
// as ._Z1fiiii 00aa7eac
