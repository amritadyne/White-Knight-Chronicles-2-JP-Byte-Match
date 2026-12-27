#include "wkc2.h"
extern int g_0141c3d0_[]; extern u32 g_014324a8_[]; extern "C" { int fn_00ab5c10(u32, const char*, int, const char*, ...); int fn_00ab45b8(const char*, int); void fn_00ab4d50(int, long long, int); int fn_00ab4800(int, void*, int); void fn_00ab2c48(int); void fn_00aaa25c(void*); }
extern "C" { static int __attribute__((noinline)) stub_00ab64d0(const char*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static int __attribute__((noinline)) stub_00ab63f8(const char*, void*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
int f_00ab6260(const char* n, void* b, int z) { int r = -1; int h = fn_00ab45b8(n, 21); if (h < 0) { if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/fileutil.c", 173, "failed to open file (%s,%d)\n", n, h); return r; } fn_00ab4d50(h, 0, 2); r = fn_00ab4800(h, b, z); fn_00ab2c48(h); return r; }
// as ._Z10f_00ab6260PKcPvi 00ab6260
