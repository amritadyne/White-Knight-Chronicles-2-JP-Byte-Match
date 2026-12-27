#include "wkc2.h"
extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern u32 g_01431570_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);
typedef long long s64; struct Gv_00a89628 { char z[284]; int m_284; char y[8436]; void* m_8724; int m_8728; float m_8732; }; extern Gv_00a89628 g_01534ce0_; extern "C" { s64 fn_00a9013c(); float fn_00a93508(s64, s64); void fn_00aa5484(float); void fn_00a935d8(float); int fn_00aa4c58(int); void* fn_00a90e24(const char*, int (*)(void*), int, int, int); }
extern "C" int fn_00a89738(void*);
extern "C" { static void __attribute__((noinline)) stub_00a895cc(float) { __asm__ volatile ("" : : : "memory"); } }
int f_00a89628(float t, int a, int n) { stub_00a895cc(t); g_01534ce0_.m_8732 = t; g_01534ce0_.m_8728 = 0; if (n <= 0) n = g_01534ce0_.m_284; g_01534ce0_.m_8724 = fn_00a90e24("sgx-async-tick", fn_00a89738, 0, a, n); if (!g_01534ce0_.m_8724) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxps3.c", 4712, "failed to create async tick thread\n"); return 0; } fn_00aa4c58(1); return 1; }
// as ._Z10f_00a89628fii 00a89628
