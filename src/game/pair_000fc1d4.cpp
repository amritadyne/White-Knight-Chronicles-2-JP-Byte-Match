#include "wkc2.h"
#include "wkc2.h"
struct S;
struct E { u32 a; u16 b, st; u32 c, d, e; void clr() { __builtin_memset(this, 0, 20); } }; struct R { u32 a; u16 b, st; u32 c, d; u8 k; };
extern "C" { static E* __attribute__((noinline)) stub_000f9420(S* p0, int p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static u8 __attribute__((noinline)) stub_000faf54(S* p0, R* p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
struct S { char p0[578784]; void* p; int k; char p1[277972]; u8 m; };
extern "C" int fn_000fc1d4(S* s, void* p, int k) { if (!p) return 0; E* e = stub_000f9420(s, 1); if (!e || e->st != 6) return 0; if (stub_000f9420(s, 5)) return 0; R r = { 0 }; r.k = 5; r.st = 0; if (!stub_000faf54(s, &r)) return 0; s->p = p; s->k = k; s->m = 3; return 1; }
