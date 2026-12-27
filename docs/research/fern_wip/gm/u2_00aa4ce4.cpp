#include "wkc2.h"
struct Q64 { char z[64]; }; struct Q144 { char z[144]; }; struct Lp { int z[3]; int m_12[15]; }; struct Gd { char z[20]; int m_20; int y[2]; Lp m_32; Q64 m_104[16]; Q144 m_1128[1]; }; Gd g_01538dd0_ = {1};
static inline int id(int k) { if (k < 0) { k = g_01538dd0_.m_32.m_12[g_01538dd0_.m_20]; if (k < 0) k = 0; } return k; } static inline Q144* at(Q144* p, int k) { return p + k; }
Q144* f(int k) { if (k < 0) { k = g_01538dd0_.m_32.m_12[g_01538dd0_.m_20]; if (k < 0) k = 0; } return (Q144*)((char*)&g_01538dd0_ + 1128) + k; }
// as ._Z1fi 00aa4ce4
