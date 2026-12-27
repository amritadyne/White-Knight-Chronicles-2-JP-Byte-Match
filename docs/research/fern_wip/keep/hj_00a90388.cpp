#include "wkc2.h"
extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern u32 g_01431570_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);
typedef unsigned long long u64; struct Aq { char z[80]; short* m_80; int m_84; char z88[128]; int z216[16]; int m_280, m_284_, m_288, m_292; }; struct Aq2 { char z[80]; short* m_80; int m_84; char z88[128]; int m_216[16]; int m_280, m_284, m_288, m_292; }; extern Aq2 g_01537780_;
void f(int x) { if (g_01537780_.m_84 <= g_01537780_.m_288) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxps3ps3.c", 1922, "couldn't append tag slot (%d,%d)\n", g_01537780_.m_288, x); return; } g_01537780_.m_80[g_01537780_.m_280] = x; g_01537780_.m_280 = (g_01537780_.m_280 + 1) % g_01537780_.m_84; g_01537780_.m_288++; g_01537780_.m_216[g_01537780_.m_292]++; }
// as ._Z1fi 00a90388
