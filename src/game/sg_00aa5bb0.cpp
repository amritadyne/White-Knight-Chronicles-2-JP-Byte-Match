#include "wkc2.h"
#include "wkc2.h"
extern "C" {  int fn_00bcb570(const char*, int, int); static void __attribute__((noinline)) stub_00aa5b28(const char*, ...) { __asm__ volatile ("" : : : "memory"); } } extern int g_0141b690_[];
extern "C" { static int __attribute__((noinline)) stub_00aa59b8(int, const char*, char*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }

int f_00aa5bb0(int a, const char* k, int* o, int d) { char b[16]; if (stub_00aa59b8(a, k, b) == 0) *o = d; else { *o = fn_00bcb570(b, 0, 10); if (g_0141b690_[0] & 4) stub_00aa5b28(" %s=%d\n", k, *o); } return *o; }
// as ._Z10f_00aa5bb0iPKcPii 00aa5bb0
