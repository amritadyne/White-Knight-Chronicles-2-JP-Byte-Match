// flags: -O2
#include "wkc2.h"
extern int g_0141b690_[]; extern void *g_0143156c_[], *g_01431570_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);
static int __attribute__((noinline)) stub_00aa150c(int, int, int, int, int, const char*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
extern "C" { int fn_00a94ce8(int, const char*, int*, int*, int*); int fn_00a95e00(const char*, int*, int*, int*, int*); }
int f(int id, const char* n, int v) { unsigned long long h__ = (u32)n; int a, b, c, r; if (id < 0) r = fn_00a95e00(n, &id, &a, &b, &c); else r = fn_00a94ce8(id, ((const char*)(u32)h__), &a, &b, &c); if (r) return stub_00aa150c(a, id, b, c, v, ((const char*)(u32)h__)); if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxsnd.c", 1183, "unknown name (%s)\((const char*)(u32)h__)", ((const char*)(u32)h__)); return -2; }
// as ._Z1fiPKci 00aa1e24
