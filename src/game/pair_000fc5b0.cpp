#include "wkc2.h"
#include "wkc2_vmath.h"
struct L { union { vf4 v; u16 h[8]; }; union { u32 a; u8 k; }; L(u8 q) { a = 0; v = (vf4){0, 0, 0, 0}; k = q; } L() { v = (vf4){0, 0, 0, 0}; a = 0; } };struct S { char p[578660]; int x; };extern "C" { static void* __attribute__((noinline)) stub_000f9420(S* p0, int p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } extern "C" { static u8 __attribute__((noinline)) stub_000faf54(S* p0, L* p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } 
extern "C" int fn_000fc5b0(S* s) { if (stub_000f9420(s, 42)) return 0; L l(42); l.h[3] = 0; if (stub_000faf54(s, &l)) { s->x = 3; return 1; } return 0; }
