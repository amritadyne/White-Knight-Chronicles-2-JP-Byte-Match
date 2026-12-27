#include "wkc2.h"
struct Q64_00aa4d38 { char z[64]; }; struct Q144_00aa4d38 { char z[144]; }; struct Lp_00aa4d38 { int z[3]; int m_12[15]; }; struct Gd_00aa4d38 { char z[20]; int m_20; int y[2]; Lp_00aa4d38 m_32; Q64_00aa4d38 m_104[16]; Q144_00aa4d38 m_1128[1]; }; Gd_00aa4d38 g_01538dd0_ = {1};
static inline int id(int k) { if (k < 0) { k = g_01538dd0_.m_32.m_12[g_01538dd0_.m_20]; if (k < 0) k = 0; } return k; } static inline Q64_00aa4d38* at(Q64_00aa4d38* p, int k) { return p + k; }
Q64_00aa4d38* f_00aa4d38(int k) { if (k < 0) { k = g_01538dd0_.m_32.m_12[g_01538dd0_.m_20]; if (k < 0) k = 0; } return (Q64_00aa4d38*)((char*)&g_01538dd0_ + 104) + k; }
// as ._Z10f_00aa4d38i 00aa4d38
