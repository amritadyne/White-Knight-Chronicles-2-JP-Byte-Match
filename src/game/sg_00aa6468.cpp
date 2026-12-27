#include "wkc2.h"
extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern u32 g_01431570_[]; extern "C" { static int __attribute__((noinline)) stub_00aa5d44(u32, const char*, int, const char*, ...) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
struct Q64_00aa6468 { char z[64]; }; struct Q144_00aa6468 { char z[144]; }; struct Lp_00aa6468 { int z[3]; int m_12[15]; }; struct Gd_00aa6468 { char z[20]; int m_20; int y[2]; Lp_00aa6468 m_32; Q64_00aa6468 m_104[16]; Q144_00aa6468 m_1128[1]; }; extern Gd_00aa6468 g_01538dd0_; extern "C" { void fn_00a9ea8c(); int fn_00a90210(int); }
int f_00aa6468(u32 a, u32 b) { if (a > 14 || b > 15) { if (g_0141b690_[0] & 1) stub_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxsys.c", 1133, "invalid output speaker layout (%d,%d)\n", (int)a, (int)b); return -1; } int o = g_01538dd0_.m_32.m_12[a]; g_01538dd0_.m_32.m_12[a] = b; fn_00a9ea8c(); return o; }
// as ._Z10f_00aa6468jj 00aa6468
