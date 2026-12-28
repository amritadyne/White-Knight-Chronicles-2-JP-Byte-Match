#include "wkc2.h"
extern "C" static void __attribute__((noinline)) stub_0049f654(void* p0, u32 p1) { __asm__ volatile ("" :  : "r"(p0), "r"(p1)); } extern "C" { int fn_0049f824(void* s, u32* const v, int n) { if (!v || !n) return 0; u32* p = v; for (int i = 0; i != n; i++, p++) { if (i == 32) return 0; stub_0049f654(s, *p); } return 1; } }
