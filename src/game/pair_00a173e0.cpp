#include "wkc2.h"
#include "wkc2.h"
extern "C" { static u32 __attribute__((noinline)) stub_00a1712c(void* p0, void* p1, int p2, int* p3) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; } }

extern "C" u32 fn_00a173e0(void* a, void* b, int c, int* o) { int t; if (!a || !o) return 2; t = 0; u32 r = stub_00a1712c(a, b, c, &t); if (r == 0 || r == 53006) { *o = t; return 0; } *o = 0; return r; }
