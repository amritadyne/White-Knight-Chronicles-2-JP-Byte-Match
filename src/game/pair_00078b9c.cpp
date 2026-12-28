#include "wkc2.h"
struct T8 { char a[8]; char b[8]; }; extern "C" { T8 g_00078b9c_0; } extern "C" static void __attribute__((noinline)) stub_000782d4(char* p0, int* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

extern "C" {
extern "C" void fn_00078b9c(char* p) { while (*p) { int n = 0; stub_000782d4(p, &n); for (int i = 0; i < 7; i++) if (g_00078b9c_0.a[i] == *p) { *p = g_00078b9c_0.b[i]; p++; goto nx; } p += n; nx:; } }
}
