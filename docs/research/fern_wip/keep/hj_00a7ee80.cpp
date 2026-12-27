#include "wkc2.h"
extern "C" { extern int g_0141b690_[]; extern void* g_0143156c_[]; int fn_00aa5d44(void*, const char*, int, const char*, ...); }
extern "C" { int fn_00a95e00(const char*, int*, int*, int*, int*); int fn_00a7ed18(int, int, void*, void*); }
static int __attribute__((noinline)) stub_00a94ce8(int, const char*, int*, int*, int*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
int f(int k, const char* n, void* a, void* b) { int x, y, z; if (k < 0) { if (!fn_00a95e00(n, &k, &x, &y, &z)) goto er; } if (k >= 0) { if (!stub_00a94ce8(k, n, &x, &y, &z)) goto er; } if (x != 16) goto er; return fn_00a7ed18(k, y, a, b); er: if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxbus.c", 1874, "unknown bus setup name (%s)\n", n); return 0; }
// as ._Z1fiPKcPvS1_ 00a7ee80
