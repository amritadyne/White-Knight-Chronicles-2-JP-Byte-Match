#include "wkc2.h"
#include "wkc2.h"
#include "wkc2_vmath.h"
struct S; struct L { union { vf4 v; u32 w[4]; struct { u32 a; u16 b, c; u32 d, e; }; }; union { u32 z; u8 k; }; L(u8 q) { z = 0; v = (vf4){0, 0, 0, 0}; k = q; } }; struct E { u16 k, h; int v; }; struct RR { u32 v; u16 k, h; int d; float t; int e; };
extern "C" { static RR* __attribute__((noinline)) stub_000f9420(S* p0, int p1) { RR* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static u8 __attribute__((noinline)) stub_000faf54(S* p0, L* p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
struct F9; struct G9 { char z[284]; F9* m; }; struct G8 { char z[8]; G9* y; u32 z1; u8 on; }; struct SC; struct H5 { char z[64]; void* a64; char z1[40]; G8* g; char z2[12]; void* a124; S* s; char z3[12]; void* a144; char z4[16]; void* a164; void* a168; }; extern H5* g_014a54b8;
struct S { char p0[840084]; u8 k; };
struct E1 { char z[3]; char b[117]; }; extern "C" { E1* fn_003f49ac(F9*); int fn_003f7eb8(F9*, char*); }
extern "C" int fn_00104258(S* s, int n) { if (stub_000f9420(s, 27)) return 0; if (n < 0) return 0; F9* m = g_014a54b8->g->y->m; E1* p = fn_003f49ac(m); if (!p) return 0; if (fn_003f7eb8(m, p[n].b)) return 0; L l(27); l.d = (u8)n; l.c = 1; if (!stub_000faf54(s, &l)) return 0; s->k = 1; return 1; }
