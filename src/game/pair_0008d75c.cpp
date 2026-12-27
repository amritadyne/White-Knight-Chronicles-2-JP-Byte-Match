#include "wkc2.h"
struct S;
extern "C" { static void __attribute__((noinline)) stub_0008d31c(S* a0, const char* a1, float* a2, float* a3, int a4) { __asm__ volatile ("" : : "r"(a0), "r"(a1), "r"(a2), "r"(a3), "r"(a4)); } }
extern "C" { int fn_000789c8(const char*); int fn_00079f78(char*, const char*, u32, u32, const char*, u8); void* fn_00bc2f30(void*, int, u32); char* fn_00bc31f0(char*, const char*); }
extern "C" int fn_0008d75c(S* s, char* o, char* in, u32 w, const char* k, u8 c) { float a, b; char buf[512]; int n = fn_000789c8(in); int m = fn_000789c8(k); stub_0008d31c(s, in, &a, &b, 0); float f = w; if (f > a) { fn_00bc31f0(o, in); return n + m; } for (int i = n, j = 0; i > 0; ) { fn_00bc2f30(buf, 0, 512); fn_00079f78(buf, in, j, i--, k, c); stub_0008d31c(s, buf, &a, &b, 0); if (f > a) { fn_00bc31f0(o, buf); return m + fn_000789c8(buf); } if (c) j++; } return 0; }
