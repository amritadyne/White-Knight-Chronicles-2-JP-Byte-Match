#include "wkc2.h"
extern int g_0141c3d0_[]; extern u32 g_014324a8_[]; extern "C" { int fn_00ab5c10(u32, const char*, int, const char*, ...); int fn_00ab45b8(const char*, int); void fn_00ab4d50(int, long long, int); int fn_00ab4800(int, void*, int); void fn_00ab2c48(int); void fn_00aaa25c(void*); }
extern "C" { static int __attribute__((noinline)) stub_00ab64d0(const char*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static int __attribute__((noinline)) stub_00ab63f8(const char*, void*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
char* f_00ab6520(void* (*al)(u32), const char* n, int* z) { int t; if (!z) z = &t; *z = stub_00ab64d0(n); if (*z < 0) return 0; char* b = (char*)al(*z + 1); if (b) { int r = stub_00ab63f8(n, b); if (*z != r) { *z = r; fn_00aaa25c(b); b = 0; } else b[r] = 0; } return b; }
// as ._Z10f_00ab6520PFPvjEPKcPi 00ab6520
