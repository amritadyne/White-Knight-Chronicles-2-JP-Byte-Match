#include "wkc2.h"
#include "wkc2.h"
#include "wkc2_vmath.h"
struct D80 { int a[20]; }; struct S { char p[578664]; int x; int y; D80 d; }; extern "C" void* fn_00bc2ee0(void*, const void*, u32);struct L { union { vf4 v; u16 h[8]; u32 w[4]; }; union { u32 a; u8 k; }; L(u8 q) { a = 0; v = (vf4){0, 0, 0, 0}; k = q; } };
extern "C" { static void* __attribute__((noinline)) stub_000f9420(S* a0, int a1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1)); return r; } static u8 __attribute__((noinline)) stub_000faf54(S* a0, L* a1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1)); return r; } }
extern "C" int fn_000fc4ec(S* s, const D80* b) { if (stub_000f9420(s, 43)) return 0; L l(43); l.h[3] = 0; if (stub_000faf54(s, &l)) { s->d = *b; s->x = 3; return 1; } return 0; }
