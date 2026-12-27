#include "wkc2.h"
struct Rg { int a, b; }; struct Gn { char z[36]; int m_36, m_40; char y[260]; int m_304; int q[1]; }; struct R2 { int m_x, m_y; }; struct Gc { char z[40]; int m_40; char y[260]; int m_304; struct { int m_0, m_4; } m_308[32]; }; extern Gc g_01538b14_; extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);
void f(int c, int a, int b) { if ((unsigned)c >= 32 || a < 0 || a > g_01538b14_.m_40 - 1 || b < 0 || b > g_01538b14_.m_40 - 1 || a > b) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxsnd.c", 3228, "invalid category sound range (%d, %d, %d)\n", c, a, b); return; } g_01538b14_.m_308[c].m_0 = a; g_01538b14_.m_308[c].m_4 = b; }
// as ._Z1fiii 00a9c598
