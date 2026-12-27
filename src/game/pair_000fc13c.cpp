#include "wkc2.h"
#include "wkc2_vmath.h"
struct L { vf4 v; union { int a; u8 k; }; }; struct S { char p[578792]; int x; };extern "C" { static void* __attribute__((noinline)) stub_000f9420(S* p0, int p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } extern "C" { static u8 __attribute__((noinline)) stub_000faf54(S* p0, L* p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } 
extern "C" int fn_000fc13c(S* s) { void* p = stub_000f9420(s, 7); if (p) return 0; L l; l.v = (vf4){0, 0, 0, 0}; l.a = (int)p; l.k = 7; u8 r = stub_000faf54(s, &l); s->x = 0; return r; }
