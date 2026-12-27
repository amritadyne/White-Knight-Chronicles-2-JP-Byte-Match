#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" u8 __attribute__((noinline)) stub_0006e9f4(void* e, vf4* n, float* d) { __asm__ volatile ("" : : "r"(e), "r"(n), "r"(d)); return 0; }
extern "C" u8 __attribute__((noinline)) stub_0006eec0(void* a, void* b, void* e, void* x, vf4 n, float d, void* y) { __asm__ volatile ("" : : "r"(a), "r"(b), "r"(e), "r"(x), "v"(n), "f"(d), "r"(y)); return 0; }
extern "C" u8 fn_0006ef50(void* a, void* b, void* e, void* x, void* y, vf4* n) { float d = 0.0f; if (!stub_0006e9f4(e, n, &d)) return 0; return stub_0006eec0(a, b, e, x, *n, d, y); }
