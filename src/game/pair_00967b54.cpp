#include "wkc2.h"
extern "C" { static int __attribute__((noinline)) stub_00967abc(void* p0, u32 p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } 
extern "C" int fn_00967b54(void* s) { int i = 0; do { if (!stub_00967abc(s, i)) return 0; } while (i++ != 5); return 1; }
