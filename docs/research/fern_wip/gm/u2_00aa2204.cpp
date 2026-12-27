#include "wkc2.h"
extern "C" { extern int g_0141b690_[]; extern void* g_0143156c_[]; int fn_00aa5d44(void*, const char*, int, const char*, ...); }
static int __attribute__((noinline)) stub_00a95398(void*, void*, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00aa150c(int, void*, void*, int, int, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
int f(void* a, void* b, int c) { if (stub_00a95398(a, b, 0)) return stub_00aa150c(0, a, b, 0, c, 0); if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxsnd.c", 1109, "unknown wave (%d,%d)\n", a, b); return -2; }
// as ._Z1fPvS_i 00aa2204
