#include "wkc2.h"
extern "C" { static int __attribute__((noinline)) stub_005b189c(void* a0, int a1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1)); return r; } }
extern "C" void fn_005b1ac0(void* s, int* a, int n) { for (int i = 0; i < n; i++) a[i] = 0; for (;;) { int k = stub_005b189c(s, 0); if (k < 0) break; if (n > k) a[k]++; } }
