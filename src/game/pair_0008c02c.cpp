#include "wkc2.h"
struct S;
extern "C" { static void __attribute__((noinline)) stub_0008bb54(S* a0, const char* a1, float* a2, float* a3, int a4, int a5) { __asm__ volatile ("" : : "r"(a0), "r"(a1), "r"(a2), "r"(a3), "r"(a4), "r"(a5)); } }
extern "C" { int fn_00078a30(const char*); int fn_00079cf8(char*, const char*, u32, u32, const char*, u8); void* fn_00bc2f30(void*, int, u32); char* fn_00bc31f0(char*, const char*); }
extern "C" int fn_0008c02c(S* s, char* o, const char* in, u32 w, const char* k, u8 c) { float a, b; char buf[512]; int n = fn_00078a30(in); int m = fn_00078a30(k); stub_0008bb54(s, in, &a, &b, 1, 0); float f = w; if (f > a) { fn_00bc31f0(o, in); return n + m; } for (int i = n, j = 0; i > 0; ) { fn_00bc2f30(buf, 0, 512); { u32 t = i--; fn_00079cf8(buf, in, j, t, k, c); } stub_0008bb54(s, buf, &a, &b, 1, 0); if (f > a) { fn_00bc31f0(o, buf); return m + fn_00078a30(buf); } if (c) j++; } return 0; }
