#include "wkc2.h"
#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_000504d0(s64 p0, u64 p1, u64 p2, u64 p3, u64 p4, u64 p5, u64 p6, u64 p7, int p8, void* p9) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4), "r"(p5), "r"(p6), "r"(p7), "r"(p8), "r"(p9)); } }
extern "C" void fn_000505a8(u64 a, u64 b, u64 c, u64 d, u32 e, u64 f, u64 g, u64 h, void* i) { stub_000504d0(a, b, c, d, e, f, g, h, 0xffffffff, i); }
