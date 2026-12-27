#include "wkc2.h"
struct Hh { int z[3]; int m_12; char y[273]; u8 m_289; char x[286]; }; struct Gh { int z[9]; Hh* m_36; int m_40; }; extern Gh g_01538b14_; extern int g_0141b690_[]; extern void* g_01431570_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);
Hh* f(int n, const char* s) { Hh* h; if (n < 0 || n > g_01538b14_.m_40 - 1 || !((h = &g_01538b14_.m_36[n])->m_12 & 1) || (h->m_289 & 2)) { if (s) { if (g_0141b690_[0] & 2) fn_00aa5d44(g_01431570_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxsnd.c", 106, "sgxSnd%s unknown ID (%d)\n", s, n); } return 0; } return h; }
// as ._Z1fiPKc 00a9c78c
