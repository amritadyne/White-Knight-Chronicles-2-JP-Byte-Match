#include "wkc2.h"
#include "wkc2.h"
struct S { int z; u32 k; }; struct B; struct X; struct B2 { char z[108]; X* dummy; }; struct A { char p[272]; B* v; }; struct Yy { char p[8]; A* a; }; struct Gg { char p[108]; Yy* q; }; extern Gg* g_014a54b8; struct B { char z[8]; char* w; }; static inline B* mg() { if (!g_014a54b8->q) return 0; if (!g_014a54b8->q->a) return 0; return g_014a54b8->q->a->v; }
extern "C" { static int __attribute__((noinline)) stub_003ca238(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" { static void* __attribute__((noinline)) stub_003ca200(S* p0, u16 p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static S* __attribute__((noinline)) stub_003ccdd0(void* p0) { S* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" int fn_003ec654(void*, u32, int, int);
extern "C" { static u16 __attribute__((noinline)) stub_003cdf94(S* p0, u32 p1) { u16 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" int fn_003ce0c8(S* s) { if (!s->k) return 0; B* m = mg(); if (!m) return 0; void* x = m->w + 108; if (!x) return 0; int n = stub_003ca238(s); for (int i = 0; i != n; i++) { void* p = stub_003ca200(s, i); if (p) { S* q = stub_003ccdd0(p); if (q) { int k = fn_003ec654(x, q->k, 0, 0); if (!k) return 0; if (stub_003cdf94(s, q->k) > k) return 0; } } } return 1; }
