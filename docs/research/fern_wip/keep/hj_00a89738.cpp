#include "wkc2.h"
extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern u32 g_01431570_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);
typedef long long s64; struct Gv { char z[284]; int m_284; char y[8436]; void* m_8724; int m_8728; float m_8732; }; extern Gv g_01534ce0_; extern "C" { s64 fn_00a9013c(); float fn_00a93508(s64, s64); void fn_00aa5484(float); void fn_00a935d8(float); int fn_00aa4c58(int); void* fn_00a90e24(const char*, int (*)(void*), int, int, int); }
int f(void*) { s64 t = fn_00a9013c(); while (!g_01534ce0_.m_8728) { s64 n = fn_00a9013c(); float d = fn_00a93508(n, t); t = n; fn_00aa5484(d); fn_00a935d8(g_01534ce0_.m_8732); } return 0; }
// as ._Z1fPv 00a89738
