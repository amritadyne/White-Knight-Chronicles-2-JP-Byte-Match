#include "wkc2.h"
extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern u32 g_01431570_[]; extern "C" { static int __attribute__((noinline)) stub_00aa5d44(u32, const char*, int, const char*, ...) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
struct Q64_00aa6520 { char z[64]; }; struct Q144_00aa6520 { char z[144]; }; struct Lp_00aa6520 { int z[3]; int m_12[15]; }; struct Gd_00aa6520 { char z[20]; int m_20; int y[2]; Lp_00aa6520 m_32; Q64_00aa6520 m_104[16]; Q144_00aa6520 m_1128[1]; }; extern Gd_00aa6520 g_01538dd0_; extern "C" { void fn_00a9ea8c(); int fn_00a90210(int); }
int f_00aa6520(int k) { int o = g_01538dd0_.m_20; switch (k) { case 16: case 17: case 18: k = fn_00a90210(k); } if ((u32)k > 14) { if (g_0141b690_[0] & 1) stub_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxsys.c", 1100, "unknown output mode (%d)\n", k); return -1; } if (g_01538dd0_.m_20 != k) { g_01538dd0_.m_20 = k; fn_00a9ea8c(); } return o; }
// as ._Z10f_00aa6520i 00aa6520
