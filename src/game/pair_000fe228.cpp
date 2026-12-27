#include "wkc2.h"
#include "wkc2.h"
struct S;
struct E { u32 a; u16 b, st; u32 c, d, e; void clr() { __builtin_memset(this, 0, 20); } }; struct R { u32 a; u16 b, st; u32 c, d; u8 k; };
extern "C" { static E* __attribute__((noinline)) stub_000f9420(S* p0, int p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { void fn_000c09dc(S*, u16, u32, int, int, int); void fn_000c07d4(S*, u16, u32, int, int); }
struct S { char p0[578368]; u64 z1 : 32; u64 b1 : 4; u64 b2 : 4; u64 z2 : 8; u64 id : 16; u32 v; int a; };
extern "C" void fn_000fe228(S* s, int a, int f) { E* e = stub_000f9420(s, 2); if (!e) return; if (f == 0) { s->a = a; e->st = 4; return; } s->b1 = 0; s->b2 = 1; e->clr(); fn_000c09dc(s, s->id, s->v, 0, 0, 5); }
