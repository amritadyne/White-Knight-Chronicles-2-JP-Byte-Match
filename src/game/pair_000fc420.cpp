#include "wkc2.h"
#include "wkc2_vmath.h"
struct S; struct L { union { vf4 v; u16 h[8]; u32 w[4]; }; union { u32 a; u8 k; }; L(u8 q) { a = 0; v = (vf4){0, 0, 0, 0}; k = q; } }; struct S { char p[578752]; u64 d; u32 b; int x; };
extern "C" { static void* __attribute__((noinline)) stub_000f9420(S* a0, int a1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1)); return r; } }
extern "C" { static u8 __attribute__((noinline)) stub_000faf54(S* a0, L* a1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1)); return r; } }
extern "C" int fn_000fc420(S* s, u32 b, u64 d) { if (stub_000f9420(s, 44)) return 0; L l(44); l.h[3] = 0; l.w[2] = 0; if (stub_000faf54(s, &l)) { s->x = 3; s->b = b; s->d = d; return 1; } return 0; }
