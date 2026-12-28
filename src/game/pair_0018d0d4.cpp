#include "wkc2.h"
struct V { u32 a; float x, y, z; }; struct S { u32 z; V v; int k; u16 y; u16 a, b, c, d, e; }; extern "C" static void __attribute__((noinline)) stub_0018a440(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" __attribute__((noinline)) V stub_0018a388(u32 k) { asm(""); V v; return v; } 
extern "C" {
extern "C" void fn_0018d0d4(S* s, int k, u32 n, u16 a, u16 b, u16 c, u16 d, u16 e) { stub_0018a440(s); if (n == -1) return; if (k > 5) return; V v = stub_0018a388(n); s->v = v; s->k = k; s->a = a; s->b = b; s->c = c; s->d = d; s->e = e; }
}
