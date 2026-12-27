#include "wkc2.h"
extern int g_0141b690_[]; extern void *g_0143156c_[], *g_01431570_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);
extern "C" void* fn_00a952ac(int, int, int*);
extern "C" { static int __attribute__((noinline)) stub_00aa150c(int, int, int, int, int, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
int f_00aa208c(int a, int b, int c, int d) { int n; if (!(int)fn_00a952ac(a, b, &n) || n <= 0) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxsnd.c", 1137, "unknown note (%d,%d,%d)\n", a, b, c); return -2; } return stub_00aa150c(1, a, b, c, d, 0); }
// as ._Z10f_00aa208ciiii 00aa208c
