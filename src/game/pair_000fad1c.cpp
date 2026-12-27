#include "wkc2.h"
#include "wkc2.h"
struct S;
struct E { u32 a; u16 b, st; u32 c, d, e; void clr() { __builtin_memset(this, 0, 20); } }; struct R { u32 a; u16 b, st; u32 c, d; u8 k; };
extern "C" { static E* __attribute__((noinline)) stub_000f9420(S* p0, int p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_000facf0(void* p0) { __asm__ volatile ("" : : "r"(p0)); } }
struct X { char z[2688]; }; struct S { char p0[578840]; X a[20]; X b[20]; };
extern "C" int fn_000fad1c(S* s) { E* e = stub_000f9420(s, 8); if (!e || e->st != 18) return 0; for (s64 i = 0; i != 20; i++) { stub_000facf0(&s->a[i]); stub_000facf0(&s->b[i]); } e->st = 9; return 1; }
