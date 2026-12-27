#include "wkc2.h"
extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern u32 g_01431570_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);
struct Q64 { char z[64]; }; struct Q144 { char z[144]; }; struct Lp { int z[3]; int m_12[15]; }; struct Gd { char z[20]; int m_20; int y[2]; Lp m_32; Q64 m_104[16]; Q144 m_1128[1]; }; extern Gd g_01538dd0_; extern "C" { void fn_00a9ea8c(); int fn_00a90210(int); }
int f(u32 a, u32 b) { if (a > 14 || b > 15) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxsys.c", 1133, "invalid output speaker layout (%d,%d)\n", (int)a, (int)b); return -1; } int o = g_01538dd0_.m_32.m_12[a]; g_01538dd0_.m_32.m_12[a] = b; fn_00a9ea8c(); return o; }
// as ._Z1fjj 00aa6468
