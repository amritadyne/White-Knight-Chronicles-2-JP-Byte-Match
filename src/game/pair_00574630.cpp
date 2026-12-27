#include "wkc2.h"
extern "C" { static int __attribute__((noinline)) stub_00570738(void* p0, u32 p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } extern "C" int fn_0055e9bc(u16);
extern "C" int fn_00574630(void* s, int i) { int k = fn_0055e9bc((u16)i); return (u16)i == (u16)stub_00570738(s, k) ? k : -1; }
