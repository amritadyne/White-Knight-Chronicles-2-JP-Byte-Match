#include "wkc2.h"
#include "wkc2.h"
struct S { char p0[1012]; int n; float w; };
extern "C" { static void __attribute__((noinline)) stub_002ab1a4(void* p0, void* p1, int p2, void* p3, int p4, float* p5) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4), "r"(p5)); } }
extern "C" { static void __attribute__((noinline)) stub_002aafd8(float* o, void* p, int q, float w, int n, int k, u64 a) { __asm__ volatile ("" : : "r"(o), "r"(p), "r"(q), "f"(w), "r"(n), "r"(k), "r"(a) : "memory"); } }
extern "C" int fn_002ab6a0(S* s, void* a, int b, void* c, int d, void* e, void* f, int g, void* h, void* i, int j, int k) { float t[32]; stub_002aafd8(t, a, b, s->w, (s->n + 1) / 2, k, g); stub_002ab1a4(h, i, g, c, d, t); stub_002ab1a4(e, f, j, a, b, t); return 0; }
