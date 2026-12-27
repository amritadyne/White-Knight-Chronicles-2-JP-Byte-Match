#include "wkc2.h"
extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern u32 g_01431570_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);
struct Cb { int a, m_4, m_8; }; struct Bk { int a, b; Cb* m_8[2]; }; struct Gv { int z; volatile int m_4; char y[40]; Bk m_48; volatile int m_64, m_68;}; extern Gv g_01534ce0_; extern "C" void fn_00a935d8(float);
void f() { while (g_01534ce0_.m_68 >= 0) { if (g_0141b690_[0] & 2) fn_00aa5d44(g_01431570_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxps3.c", 4273, "voice command not finished yet (state=%d,id=%d,%", g_01534ce0_.m_4, g_01534ce0_.m_68, g_01534ce0_.m_64); fn_00a935d8(0.0001f); } int k = g_01534ce0_.m_64; g_01534ce0_.m_68 = k; k = !k; g_01534ce0_.m_64 = k; g_01534ce0_.m_48.m_8[k]->m_8 = 0; }
// as ._Z1fv 00a89420
