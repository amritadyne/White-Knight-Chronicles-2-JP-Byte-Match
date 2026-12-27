#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_00965dd0(void* p0, u32 p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } } 
extern "C" int fn_00965e4c(void* s) { int i = 0; do stub_00965dd0(s, i); while (i++ != 5); return 1; }
