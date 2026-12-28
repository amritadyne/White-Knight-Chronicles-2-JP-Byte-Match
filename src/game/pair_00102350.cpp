#include "wkc2.h"
#include "wkc2.h"
#include "wkc2_vmath.h"
struct S; struct L { union { vf4 v; u32 w[4]; struct { u32 a; u16 b, c; u32 d, e; }; }; union { u32 z; u8 k; }; L(u8 q) { z = 0; v = (vf4){0, 0, 0, 0}; k = q; } }; struct E { u16 k, h; int v; }; struct RR { u32 v; u16 k, h; int d; float t; int e; };
extern "C" { static RR* __attribute__((noinline)) stub_000f9420(S* p0, int p1) { RR* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static u8 __attribute__((noinline)) stub_000faf54(S* p0, L* p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
struct P5 { char z[43376]; void (*a)(); void (*b)(); }; struct S { char p0[578772]; int q; char p1[272764]; int c; int p; u8 z9; u8 d; char p2[4462]; P5* p5; char p3[744]; u64 z0 : 52; u64 b52 : 1; u64 b53 : 1; u64 z54 : 4; u64 b58 : 1; u64 b59 : 1; u64 z60 : 4; };
extern "C" { static void __attribute__((noinline)) stub_0010204c(S* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" { void fn_0010f4a0(); void fn_00105f78(); }
extern "C" int fn_00102350(S* s) { if (stub_000f9420(s, 9)) return 0; L l(9); int x_0 = stub_000faf54(s, &l);  if (!x_0) return 0; s->q = 0; P5* p = s->p5; p->a = fn_0010f4a0; p->b = fn_00105f78; stub_0010204c(s); s->q = 0; s->b52 = 0; s->b53 = 0; s->p = 0; s->c = 0; s->d = 0; s->b58 = 0; s->b59 = 0; return 1;}
