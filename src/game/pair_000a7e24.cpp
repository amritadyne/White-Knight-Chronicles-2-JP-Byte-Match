#include "wkc2.h"
#include "wkc2.h"
typedef void* P;
extern "C" u8 __attribute__((noinline)) stub_000a7c3c(u64 a, u64 b, u64 c, u64 d, u64 e, float f, void* t, u64 g, u64 h, void* i, void* j, void* k) { __asm__ volatile ("" : : "r"(a), "r"(b), "r"(c), "r"(d), "r"(e), "f"(f), "r"(t), "r"(g), "r"(h), "r"(i), "r"(j), "r"(k)); return 0; }
extern "C" u8 fn_000a7e24(u64 a, u64 b, u64 c, u64 d, u64 e, float f, u64 g, u64 h, P i, P j, P k) { char t[16]; return stub_000a7c3c(a, b, c, d, e, f, t, g, h, i, j, k); }
