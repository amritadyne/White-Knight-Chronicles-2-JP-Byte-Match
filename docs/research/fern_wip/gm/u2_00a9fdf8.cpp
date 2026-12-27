#include "wkc2.h"
typedef __builtin_va_list va_list; extern "C" int vsprintf(char*, const char*, va_list);
static void __attribute__((noinline)) stub_00a9fc54(char*, int, float) { __asm__ volatile ("" : : : "memory"); }
static int __attribute__((noinline)) stub_00a9c3ac(int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
void f(const char* s, int a, float c, ...) { va_list v; __builtin_va_start(v, c); char b[1024]; vsprintf(b, s, v); int q = -128; if (a > -129) { q = a; if (a > 128) q = 128; } stub_00a9fc54(b, stub_00a9c3ac(q), c); }
// as ._Z1fPKcifz 00a9fdf8
