#include "wkc2.h"
extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);
extern "C" { int fn_00a94ce8(int, const char*, int*, int*, int*); int fn_00a95e00(const char*, int*, int*, int*, int*); static int __attribute__((noinline)) stub_00a7db48(int, int, void*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" int fn_00a7dc24(int id, const char* n, void* c) { int t, a, b; if ((id < 0 ? fn_00a95e00(n, &id, &t, &a, &b) : fn_00a94ce8(id, n, &t, &a, &b)) && t == 17) return stub_00a7db48(id, a, c); if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxbus.c", 2256, "unknown bus parameter request name (%s)\n", n); return -1; }
// as .fn_00a7dc24 00a7dc24
