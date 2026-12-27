#include "wkc2.h"
extern int g_0141b690_[]; extern void *g_0143156c_[], *g_01431570_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);
struct Sy { int z0; int m_4; int m_8; int m_12; int m_16; }; extern "C" { extern void* (*g_0143157c_)(u32); void* fn_00bc80a0(void*, int, u32); void fn_00aa47f0(void*); extern Sy g_01538dd0_; }
void* f(int n, int z) { void* p = g_0143157c_(n); if (!p) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxsys.c", 171, "can't allocate memory (%d)\n", n); return 0; } if ((u32)p & 15) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxsys.c", 177, "alignment error (%X)\n", p); fn_00aa47f0(p); return 0; } if (z) fn_00bc80a0(p, 0, n); g_01538dd0_.m_16 += n; return p; }
// as ._Z1fii 00aa6780
