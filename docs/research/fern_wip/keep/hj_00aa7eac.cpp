#include "wkc2.h"
struct Vc { int a, b, c, d; }; struct Vv { char z[12]; Vc m_12[40]; }; Vv g_01539b38_; extern int g_0141b690_[]; extern void* g_0143156c_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);
void f(int a, int b, int c, int d) { if (a < 32u && b == 0 && c <= d) { int l = g_01539b38_.m_12[0].a, h = g_01539b38_.m_12[0].b; int s = c + l; if (l <= s && h >= s) { int e = d + l; if (l <= e && h >= e) { Vc* v = &g_01539b38_.m_12[a + 8]; v->d = s; v->c = e - s + 1; v->a = s; v->b = e; return; } } } if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxvo.c", 178, "invalid category range (%d,%d,%d,%d)\n", a, b, c, d); }
// as ._Z1fiiii 00aa7eac
