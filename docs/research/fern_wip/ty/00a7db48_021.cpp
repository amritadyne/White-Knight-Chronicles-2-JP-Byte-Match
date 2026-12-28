// flags: -O2
#include "wkc2.h"
extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);
extern "C" { void* fn_00a96fd8(int, int); int fn_00a7X(int, int, void*, void*); }
extern "C" int fn_00a7db48(int a, int b, void* c) { void* p = fn_00a96fd8(a, b); if (p) return fn_00a7X(a, b, p, c); if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxbus.c", 2223, "unknown bus parameter request (%d,%d)\n", a, b); return 0; }
