#include "wkc2.h"
extern int g_0141c3d0_[]; extern u32 g_014324a8_[]; extern "C" { int fn_00ab5c10(u32, const char*, int, const char*, ...); int fn_00ab45b8(const char*, int); void fn_00ab4d50(int, long long, int); int fn_00ab4800(int, void*, int); void fn_00ab2c48(int); void fn_00aaa25c(void*); }
extern "C" { static int __attribute__((noinline)) stub_00ab64d0(const char*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static int __attribute__((noinline)) stub_00ab63f8(const char*, void*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
void* f_00ab667c(void* (*al)(u32), const char* n, int* z) { int t; if (!z) z = &t; *z = stub_00ab64d0(n); void* b = 0; if (*z >= 0 && (b = al(*z)) != 0) { int r = stub_00ab63f8(n, b); if (*z != r) { *z = r; fn_00aaa25c(b); b = 0; } } return b; }
// as ._Z10f_00ab667cPFPvjEPKcPi 00ab667c
