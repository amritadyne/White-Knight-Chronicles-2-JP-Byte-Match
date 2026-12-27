#include "wkc2.h"
#include "wkc2.h"
struct S;
struct E { u32 a; u16 b, st; u32 c, d, e; void clr() { __builtin_memset(this, 0, 20); } }; struct R { u32 a; u16 b, st; u32 c, d; u8 k; };
extern "C" { static E* __attribute__((noinline)) stub_000f9420(S* p0, int p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static u8 __attribute__((noinline)) stub_000faf54(S* p0, R* p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static u8 __attribute__((noinline)) stub_000f92ec() { u8 r; __asm__ volatile ("" : "=r"(r) : ); return r; } }
extern "C" { static void __attribute__((noinline)) stub_000f93c0() { __asm__ volatile ("" : : ); } }
struct S { char p0[578648]; int z; int a; };
extern "C" int fn_000fc75c(S* s, int a, u16 b, u32 c, u32 d) { if (stub_000f9420(s, 4)) return 0; if (stub_000f92ec()) return 0; stub_000f93c0(); R r = { 0 }; r.k = 4; r.st = 0; r.b = b; r.a = c; r.c = d; if (!stub_000faf54(s, &r)) return 0; s->a = a; s->z = 0; return 1; }
