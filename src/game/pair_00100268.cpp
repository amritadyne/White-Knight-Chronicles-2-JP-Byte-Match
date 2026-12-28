#include "wkc2.h"
struct E { u32 a; union { u32 b; struct { u16 h, k; }; }; u32 c, d, e; void clr() { a = 0; b = 0; c = 0; d = 0; e = 0; } }; struct S { char p[786032]; u32 x; }; extern "C" void fn_000c07d4(S*, u16, u32, int, u32); extern "C" static E* __attribute__((noinline)) stub_000f9420(S* p0, int p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" void fn_00100268(S* s, int a) { E* e = stub_000f9420(s, 38); if (!e) return; if (!a) e->k = 8; else { fn_000c07d4(s, e->h, e->a, 1, s->x); e->clr(); } }
}
