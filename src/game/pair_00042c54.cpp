#include "wkc2.h"
extern "C" { static int __attribute__((noinline)) stub_00042a30(void* a0, int a1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1)); return r; } }
extern "C" void fn_00042c54(void* s, int* a, int n) { for (int i = 0; i < n; i++) a[i] = 0; for (;;) { int k = stub_00042a30(s, 0); if (k < 0) break; if (n > k) a[k]++; } }
