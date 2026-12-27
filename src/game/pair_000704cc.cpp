#include "wkc2.h"
extern "C" { static int __attribute__((noinline)) stub_00070124(u32 p0, u16 p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } 
extern "C" u32 fn_000704cc(u32 a, u32 b, u32 i) { if (i > 15) return 0; u32 lo = a, d = b - a; if (a > b) { lo = b; d = a - b; } return lo + stub_00070124(d, (u16)i); }
