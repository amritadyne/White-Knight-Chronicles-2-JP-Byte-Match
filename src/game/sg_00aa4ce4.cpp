#include "wkc2.h"
struct Q64_00aa4ce4 { char z[64]; }; struct Q144_00aa4ce4 { char z[144]; }; struct Lp_00aa4ce4 { int z[3]; int m_12[15]; }; struct Gd_00aa4ce4 { char z[20]; int m_20; int y[2]; Lp_00aa4ce4 m_32; Q64_00aa4ce4 m_104[16]; Q144_00aa4ce4 m_1128[1]; }; Gd_00aa4ce4 g_01538dd0_ = {1};
static inline int id(int k) { if (k < 0) { k = g_01538dd0_.m_32.m_12[g_01538dd0_.m_20]; if (k < 0) k = 0; } return k; } static inline Q144_00aa4ce4* at(Q144_00aa4ce4* p, int k) { return p + k; }
Q144_00aa4ce4* f_00aa4ce4(int k) { if (k < 0) { k = g_01538dd0_.m_32.m_12[g_01538dd0_.m_20]; if (k < 0) k = 0; } return (Q144_00aa4ce4*)((char*)&g_01538dd0_ + 1128) + k; }
// as ._Z10f_00aa4ce4i 00aa4ce4
