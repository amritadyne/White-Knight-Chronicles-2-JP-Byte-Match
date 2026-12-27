#include "wkc2.h"
#include "wkc2.h"
#include "wkc2_vmath.h"
struct S; struct L { union { vf4 v; u32 w[4]; struct { u32 a; u16 b, c; u32 d, e; }; }; union { u32 z; u8 k; }; L(u8 q) { z = 0; v = (vf4){0, 0, 0, 0}; k = q; } }; struct E { u16 k, h; int v; }; struct RR { u32 v; u16 k, h; int d; float t; int e; };
extern "C" { static RR* __attribute__((noinline)) stub_000f9420(S* p0, int p1) { RR* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static u8 __attribute__((noinline)) stub_000faf54(S* p0, L* p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
union FK { struct { int v; u8 k; }; struct { u64 z : 40, a : 1, b : 1, z1 : 22; }; }; struct S { char p0[774392]; FK f; };
extern "C" { static void __attribute__((noinline)) stub_000f9e34(S* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" u8 fn_00144a28(int);
extern "C" int fn_00101204(S* s, int n) { if (stub_000f9420(s, 23)) return 0; L l(23); l.b = 0; l.a = 0; l.c = 1; if (!stub_000faf54(s, &l)) return 0; if (fn_00144a28(n)) { s->f.v = n; s->f.k = 1; s->f.a = 0; s->f.b = 0; return 1; } stub_000f9e34(s); return 0; }
