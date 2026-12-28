#include "wkc2.h"
struct R { u32 a[4]; u32 b; }; struct E { char p[6]; s16 h; u8 b8; float f; u32 u16_; }; struct S { char p[28]; E* e; s16 n, h34; }; struct K { char p[16]; float f; };
extern "C" { static int __attribute__((noinline)) stub_003719b0(S* s, K* k) { int r; asm volatile("" : "=r"(r) : "r"(s), "r"(k)); return r; }
static R __attribute__((noinline)) stub_003713a0(S* s, K* k, u32 i) { R r; asm volatile("" : "=m"(r) : "r"(s), "r"(k), "r"(i)); return r; }
static void __attribute__((noinline)) stub_003706fc(E* s, R p) { asm volatile("" : : "r"(s), "r"(&p)); }
static s16 __attribute__((noinline)) stub_00370954(S* s) { s16 r; asm volatile("" : "=r"(r) : "r"(s)); return r; }
static void __attribute__((noinline)) stub_00370924(S* s) { asm volatile("" : : "r"(s)); }
int fn_00371af8(S* s, K* k, int p) { if (!k) return 0; int n = stub_003719b0(s, k); for (int i = 0; i != n; i++) { E* e = &s->e[s->h34]; stub_003706fc(e, stub_003713a0(s, k, i)); e->h = p; e->b8 |= 1; e->f = k->f; if (s->e[stub_00370954(s)].b8 & 1) stub_00370924(s); } return 1; } }
