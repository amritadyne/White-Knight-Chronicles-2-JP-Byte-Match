#include "wkc2.h"
#include "wkc2.h"
#include "wkc2_vmath.h"
struct L { union { vf4 v; u16 h[8]; u32 w[4]; }; union { u32 a; u8 k; }; L(u8 q) { a = 0; v = (vf4){0, 0, 0, 0}; k = q; } }; struct S { char p[774392]; u32 x; };
extern "C" { static void* __attribute__((noinline)) stub_000f9420(S* p0, int p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static u8 __attribute__((noinline)) stub_000faf54(S* p0, L* p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_000f9eec(S* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" { static void __attribute__((noinline)) stub_000f9f98(S* p0, int p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } }
extern "C" int fn_000fb7f8(S* s, u32 b) { if (stub_000f9420(s, 24)) return 0; L l(24); if (stub_000faf54(s, &l)) { s->x = b; stub_000f9eec(s, 1); stub_000f9f98(s, 1, 0); stub_000f9f98(s, 0, 0); return 1; } return 0; }
