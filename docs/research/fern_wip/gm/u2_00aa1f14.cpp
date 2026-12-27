#include "wkc2.h"
typedef __builtin_va_list va; extern "C" int fn_01056944(char*, const char*, va);
static int __attribute__((noinline)) stub_00aa1e24(int, const char*, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
int f(int a, const char* p, int c, ...) { char b[1024]; va v; __builtin_va_start(v, c); fn_01056944(b, p, v); __builtin_va_end(v); return stub_00aa1e24(a, b, c); }
// as ._Z1fiPKciz 00aa1f14
