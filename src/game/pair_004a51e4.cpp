#include "wkc2.h"
extern "C" static void __attribute__((noinline)) stub_004a4ed4(void* p0, void* p1) { __asm__ volatile ("" :  : "r"(p0), "r"(p1)); } extern "C" { int fn_004a51e4(void* s, u32* const v, int n) { if (!v || !n) return 0; u32* p = v; for (int i = 0; i != n; i++, p++) { if (i == 32) return 0; stub_004a4ed4(s, (void*)(*p)); } return 1; } }
