#include "wkc2.h"
extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern u32 g_01431570_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);
struct Q64 { char z[64]; }; struct Q144 { char z[144]; }; struct Lp { int z[3]; int m_12[15]; }; struct Gd { char z[20]; int m_20; int y[2]; Lp m_32; Q64 m_104[16]; Q144 m_1128[1]; }; extern Gd g_01538dd0_; extern "C" { void fn_00a9ea8c(); int fn_00a90210(int); }
Q144* f(int k) { int zz0_ = k; if (k < 0) { k = g_01538dd0_.m_32.m_12[g_01538dd0_.m_20]; if (k < 0) k = 0; } return &g_01538dd0_.m_1128[zz0_]; }
// as ._Z1fi 00aa4ce4
