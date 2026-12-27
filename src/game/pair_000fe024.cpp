#include "wkc2.h"
#include "wkc2.h"
struct S;
struct E { u32 a; u16 b, st; u32 c, d, e; void clr() { __builtin_memset(this, 0, 20); } }; struct R { u32 a; u16 b, st; u32 c, d; u8 k; };
extern "C" { static E* __attribute__((noinline)) stub_000f9420(S* p0, int p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { void fn_000c09dc(S*, u16, u32, int, int, int); void fn_000c07d4(S*, u16, u32, int, int); }
extern "C" void fn_000fe024(S* s, int k) { E* e = stub_000f9420(s, 14); if (!e) return; if (k == 1) fn_000c09dc(s, e->b, e->a, 1, 0, 5); else fn_000c09dc(s, e->b, e->a, 0, 0, 5); e->clr(); }
