#include "wkc2.h"
typedef int (*F)(const char*); extern F const g_013551b8[];
extern "C" { static int __attribute__((noinline)) stub_0007820c(const char* a0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(a0)); return r; } }
extern "C" u32 fn_000782d4(const char* s, int* n) { char c = *s; if (c == 0) { *n = 0; return 0; } if (c == 10) { *n = 1; return 10; } if (c == 13) { *n = 1; if (s[1] == 10) *n = 2; return 10; } if (c == 92 && s[1] == 110) { *n = 2; return 10; } int k = stub_0007820c(s); *n = k; if (((k - 1) & ~3) == 0) return g_013551b8[k - 1](s); return -1; }
