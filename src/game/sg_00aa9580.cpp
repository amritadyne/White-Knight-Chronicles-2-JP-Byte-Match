#include "wkc2.h"
extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern u32 g_01431570_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);
extern "C" { int fn_00a94ce8(int, const char*, int*, int*, int*); int fn_00a95e00(const char*, int*, int*, int*, int*); }
extern "C" { static int __attribute__((noinline)) stub_00aa924c(int, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
static inline int gc(int* i, const char* n, int* t, int* a, int* b) { return *i >= 0 ? fn_00a94ce8(*i, n, t, a, b) : fn_00a95e00(n, i, t, a, b); } static inline int gd(int& i, const char* n, int* t, int* a, int* b) { if (i < 0) return fn_00a95e00(n, &i, t, a, b); return fn_00a94ce8(i, n, t, a, b); } static inline int ge(int& i, const char* n, int* t, int* a, int* b) { if (i >= 0) return fn_00a94ce8(i, n, t, a, b); return fn_00a95e00(n, &i, t, a, b); }
int f_00aa9580(int id, const char* n) { int t, a, b; if ((id < 0 ? fn_00a95e00(n, &id, &t, &a, &b) : fn_00a94ce8(id, n, &t, &a, &b)) && t == 18) return stub_00aa924c(id, a); if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxconf.c", 742, "unknown config name (%s)\n", n); return 0; }
// as ._Z10f_00aa9580iPKc 00aa9580
