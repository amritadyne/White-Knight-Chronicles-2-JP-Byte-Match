#include "wkc2.h"
#include "wkc2.h"
struct S;struct F9; struct G9 { G9() {} char z[284]; F9* m; }; struct G8 { signed char z[8]; G9* y; u32 z1; u8 on; }; struct SC; struct H5 { u8 z[64]; void* a64; char z1[40]; G8* g; char z2[12]; void* a124; S* s; char z3[12]; void* a144; char z4[16]; void* a164; void* a168; }; extern H5* g_014a54b8;
extern bool g_0152df1a, g_0152df6c, g_0152df6d; 
extern "C" { static int __attribute__((noinline)) stub_000f9420(S* p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { void fn_003f6f84(F9*, int); void* fn_003f4904(F9*, int); int fn_00bc2f30(void*, int, u32); }
extern "C" void fn_00110174(int k) { if (g_0152df1a || !g_0152df6c || !g_0152df6d) return; __typeof__(g_014a54b8->s) x_0 = g_014a54b8->s; S* s = x_0; if (!s) return; G8* g = g_014a54b8->g; if (!g || !g->on) return; F9* m = g->y->m; int a = stub_000f9420(s, 10); __typeof__(stub_000f9420(s, 9)) x_1 = stub_000f9420(s, 9); a |= x_1; if (a != 0) fn_003f6f84(m, k); else { void* p = fn_003f4904(m, k); if (p) fn_00bc2f30(p, 0, 120); }}
