#include "wkc2.h"
typedef __builtin_va_list va_list; extern "C" int vsprintf(char*, const char*, va_list);
extern "C" { static void __attribute__((noinline)) stub_00a9fc54(char*, int, float) { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static int __attribute__((noinline)) stub_00a9c3ac(int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
void f_00a9fd40(const char* s, float a, float c, ...) { va_list v; __builtin_va_start(v, c); char b[1024]; vsprintf(b, s, v); int q; if (!(a < 1.0f)) q = 4096; else if (a < -1.0f) q = -4096; else q = (int)(a * 4096.0f); stub_00a9fc54(b, q, c); }
// as ._Z10f_00a9fd40PKcffz 00a9fd40
