#include "wkc2.h"
typedef __builtin_va_list va_list; extern "C" int vsprintf(char*, const char*, va_list);
static int __attribute__((noinline)) stub_00a9fc54(char*, int, float) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a9c3ac(int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
int f(const char* s, float a, float c, ...) { va_list v; __builtin_va_start(v, c); char b[1024]; vsprintf(b, s, v); int q = 4096; if (!(a >= 1.0f)) { q = -4096; if (!(a < -1.0f)) q = (int)(a * 4096.0f); } return stub_00a9fc54(b, q, c); }
// as ._Z1fPKcffz 00a9fd40
