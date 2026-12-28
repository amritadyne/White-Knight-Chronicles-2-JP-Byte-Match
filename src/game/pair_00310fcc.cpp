#include "wkc2.h"
struct N { u32 z[2]; u32 nx; }; struct E { u32 z[3]; }; struct S { char p[268]; u32 on; char q[132]; E e[16]; }; extern "C" static u32 __attribute__((noinline)) stub_003100e8(u32 p0, E* p1) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static void __attribute__((noinline)) stub_003104a8(S* p0, N* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" static void __attribute__((noinline)) stub_0031001c(u32 p0, E* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

extern "C" {
extern "C" void fn_00310fcc(S* s, u32 a, u16 i) {  if (!s->on) return; u32 n = stub_003100e8(a, &s->e[i]); u32 k = n; while (k) { N* p = (N*)k; stub_003104a8(s, p); u32 he1_ = p->nx; k = he1_; } stub_0031001c(n, s->e);  }
}
