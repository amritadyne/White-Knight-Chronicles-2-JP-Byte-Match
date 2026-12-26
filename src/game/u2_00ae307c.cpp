extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
extern "C" { static __attribute__((noinline)) u64 stub_fn_00ae2e00(void* a0, u64 a1, u64 a2, u64 a3, u32 a4, u64 a5, u32 a6, u64 a7, u64 a8, u64 a9, u32 a10) { u64 r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2), "r"(a3), "r"(a4), "r"(a5), "r"(a6), "r"(a7), "r"(a8), "r"(a9), "r"(a10)); stub_any(); return r; } }
u64 f_00ae307c(void* a, u64 b, u64 c, u64 d, u64 e, u64 g, u64 h, u64 i, u32 j) { return stub_fn_00ae2e00(a, b, c, d, 0, e, 0, g, h, i, j); }
// as ._Z10f_00ae307cPvyyyyyyyj 00ae307c
