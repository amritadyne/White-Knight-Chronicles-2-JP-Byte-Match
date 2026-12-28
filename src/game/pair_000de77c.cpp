#include "wkc2.h"
struct K { u32 a, b, c; }; struct S { u32 z; void* p; u32 n; char q[64]; K k; }; extern "C" static void __attribute__((noinline)) stub_000de614(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" void fn_0002b8ec(K, void*, u32);
extern "C" {
extern "C" void fn_000de77c(S* s) { if (s->p) { fn_0002b8ec(s->k, s->p, s->n); stub_000de614(s); } }
}
