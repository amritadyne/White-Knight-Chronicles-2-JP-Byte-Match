#include "wkc2.h"
#include "wkc2.h"
struct S { char p0[15426]; u8 q; u16 m; s8 n; char p1[5741]; char h[4]; bool p2[21884]; char nm[4]; char p3[272]; u8 on; char p4[23]; s8 a; s8 b; };
struct T5 { int z[10]; int a, b; u64 c; }; extern int g_014a51cc;
extern "C" { static void __attribute__((noinline)) stub_0011d378(S* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" { void fn_0011d838(); int fn_00126f60(int); int fn_00126ff8(int); int fn_00bc55a0(T5*, void (*)(), void*); }
extern "C" int fn_00123738(S* s) { int st = s->b; if (st == 1) { int k = g_014a51cc; T5 t; __builtin_memset(&t, 0, 56); t.b = fn_00126f60(k); t.a = fn_00126ff8(k); stub_0011d378(s); if (fn_00bc55a0(&t, fn_0011d838, s->h)) return 0; s->m = 5; s->n = -1; return 1;} if (0 == st) { s->q = 0; return 0; } return 1; }
