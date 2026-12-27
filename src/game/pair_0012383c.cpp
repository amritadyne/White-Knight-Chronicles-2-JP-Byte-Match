#include "wkc2.h"
#include "wkc2.h"
struct S { char p0[15426]; u8 q; u16 m; s8 n; char p1[5741]; char h[4]; char p2[21884]; char nm[4]; char p3[272]; u8 on; char p4[23]; s8 a; s8 b; };
struct T5 { int z[6]; int a; };
extern "C" { static void __attribute__((noinline)) stub_0011d378(S* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" { static void __attribute__((noinline)) stub_0011d428(S* p0, int p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } }
extern "C" { void fn_00120734(); int fn_00bc55b0(T5*, void (*)(), void*); }
extern "C" int fn_0012383c(S* s) { int st = s->a; if (st == 1) { T5 t; __builtin_memset(&t, 0, 28); t.a = 1; stub_0011d378(s); if (fn_00bc55b0(&t, fn_00120734, s->h)) { stub_0011d428(s, 0, 4408); s->q = 0; return 0; } s->b = -1; s->m = 4; return 1; } if (st == 0) { s->q = 0; return 0; } return 1; }
