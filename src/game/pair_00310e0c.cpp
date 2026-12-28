#include "wkc2.h"
struct N { u32 k; u32 y; u32 nx; char p[12]; u8 b; }; struct S { char p[540]; void* a; void* b; }; extern "C" static N* __attribute__((noinline)) stub_00310434(S* p0, int p1, u16 p2) { N* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
extern "C" static void __attribute__((noinline)) stub_00310900(S* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" void fn_00310e0c(S* s, int a, u32 k, u16 c) { for (N* n = stub_00310434(s, a, k); n; n = (N*)n->nx) { if (n->k != k) break; if ((n->b & 15) == c) { s->b = s->a; s->a = n; return; } } return stub_00310900(s); }
}
