#include "wkc2.h"
#include "wkc2.h"
struct S; struct P { char z[72]; float a, b; int c; }; struct GF { float f; }; extern GF g_01414198;
extern "C" { static int __attribute__((noinline)) stub_00018da8(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" { static P* __attribute__((noinline)) stub_000197e4(S* p0, int p1) { P* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static void* __attribute__((noinline)) stub_000194e4(S* p0, int p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static float __attribute__((noinline)) stub_00019af4(void* p0) { float r; __asm__ volatile ("" : "=f"(r) : "r"(p0)); return r; } }
extern "C" float fn_00019b0c(S* s) { int i = stub_00018da8(s); if (i == -1) return 0.0f; P* p = stub_000197e4(s, i); if (!p) return 0.0f; void* q = stub_000194e4(s, 0); float f = q ? stub_00019af4(q) : 1.0f; return f * g_01414198.f * p->b * p->a * (p->c / 128.0f); }
