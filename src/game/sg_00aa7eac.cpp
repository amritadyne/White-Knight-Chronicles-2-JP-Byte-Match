#include "wkc2.h"
extern "C" { extern int g_0141b690_[]; extern void* g_0143156c_[]; void fn_00aa5d44(void*, const char*, int, const char*, ...); void fn_00aa5b28(const char*, ...); }
struct Rg_00aa7eac { int a, b, c, d; }; struct Gc_00aa7eac { int z[3]; int m_12, m_16; int y[27]; struct { int h[3]; Rg_00aa7eac r[32]; } m_128; }; extern "C" { extern Gc_00aa7eac g_01539b38_; }
static inline int in(int v) { return g_01539b38_.m_12 <= v && v <= g_01539b38_.m_16; }
static inline int in2(int v) { if (v < g_01539b38_.m_12) return 0; if (g_01539b38_.m_16 < v) return 0; return 1; }
static inline int in3(int v, int a, int b) { return a <= v && v <= b; }
void f_00aa7eac(int k, int x, int a, int b) { if ((u32)k > 31 || x != 0 || a > b) { er: if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxvo.c", 178, "invalid category range (%d,%d,%d,%d)\n", k, x, a, b); return; } { int lo = g_01539b38_.m_12; int hi = g_01539b38_.m_16; int s = a + lo; if (s < lo || hi < s) goto er; int t = b + lo; if (t < lo || hi < t) goto er; g_01539b38_.m_128.r[k].a = s; g_01539b38_.m_128.r[k].b = t; g_01539b38_.m_128.r[k].c = t - s + 1; g_01539b38_.m_128.r[k].d = s; } }
// as ._Z10f_00aa7eaciiii 00aa7eac
