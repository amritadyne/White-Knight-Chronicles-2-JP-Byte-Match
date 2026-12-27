#include "wkc2.h"
typedef long long s64;
extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern u32 g_01431570_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);
extern "C" int fn_00a952ac(s64, s64, int*);
static int __attribute__((noinline)) stub_00aa150c(int, s64, s64, int, int, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
int f(s64 a, s64 b, int c, int d) { int n; if (!fn_00a952ac(a, b, &n) || n <= 0) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxsnd.c", 1137, "unknown note (%d,%d,%d)\n", a, b, c); return -2; } return stub_00aa150c(1, a, b, c, d, 0); }
// as ._Z1fxxii 00aa208c
