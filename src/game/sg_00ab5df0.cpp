#include "wkc2.h"
extern "C" { static int __attribute__((noinline)) stub_00ab5ce4(int, const char*, char*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } int fn_00bcb570(const char*, int, int); static void __attribute__((noinline)) stub_00ab5b60(const char*, ...) { __asm__ volatile ("" : : : "memory"); } } extern int g_0141c3d0_[];
int f_00ab5df0(int a, const char* k, int* o, int d) { char b[16]; if (stub_00ab5ce4(a, k, b) == 0) *o = d; else { *o = fn_00bcb570(b, 0, 10); if (g_0141c3d0_[0] & 4) stub_00ab5b60("sgsfile : %s=%d\n", k, *o); } return *o; }
// as ._Z10f_00ab5df0iPKcPii 00ab5df0
