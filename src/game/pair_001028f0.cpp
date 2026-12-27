#include "wkc2.h"
#include "wkc2.h"
#include "wkc2_vmath.h"
struct S; struct L { union { vf4 v; u32 w[4]; struct { u32 a; u16 b, c; u32 d, e; }; }; union { u32 z; u8 k; }; L(u8 q) { z = 0; v = (vf4){0, 0, 0, 0}; k = q; } }; struct E { u32 k, h; int v; }; struct RR { int v; u16 k, h; int d; float t; int e; };
extern "C" { static RR* __attribute__((noinline)) stub_000f9420(S* p0, int p1) { RR* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static u8 __attribute__((noinline)) stub_000faf54(S* p0, L* p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
struct S { char p0[773940]; u8 n; };
extern "C" { static void __attribute__((noinline)) stub_00102810(S* p0, u32 p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" { static void __attribute__((noinline)) stub_000f9bb8(S* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" { int fn_000c09dc(S*, u16, u32, int, int, int); void fn_0041967c(int); }
extern "C" void fn_001028f0(S* s, int f) { __typeof__(stub_000f9420(s, 18)) x_0 = stub_000f9420(s, 18); RR* e = x_0; if (e) { if (f == 1) { stub_00102810(s, (u32)(s->n * 60000) / 32 * 32); fn_000c09dc(s, e->k, e->v, 1, 0, 5); fn_0041967c(1); } else fn_000c09dc(s, e->k, e->v, 0, 0, 5); } stub_000f9bb8(s);}
