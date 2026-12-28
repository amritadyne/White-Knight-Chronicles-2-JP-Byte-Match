#include "wkc2.h"
#include "wkc2.h"
struct T5 { int z[6]; int a, b; int c; int z1; int e; union { int f; u8 g; }; int h; char* s; };
struct S { char p0[19920]; u8 q; char p1[1251]; char h[4]; char p2[22164]; int c; char p3[16]; u8 on; };
extern "C" { static void __attribute__((noinline)) stub_0011d378(S* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" { void fn_0011e424(); int fn_00bc5450(T5*, void (*)(), void*); }
extern "C" int fn_00120314(S* s, void* x, int f) { if (s->on != 1) return 0; T5 t; __builtin_memset(&t, 0, 52); if (f == 1) t.a = 1; else t.a = 3; t.b = 4; t.c = s->c; t.g = 1; stub_0011d378(s); if (fn_00bc5450(&t, fn_0011e424, s->h)) return 0; s->q = -1; return 1; }
