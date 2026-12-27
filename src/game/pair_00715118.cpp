#include "wkc2.h"
extern "C" { static int __attribute__((noinline)) stub_00714a5c(void* a0) { __asm__ volatile ("" : : "r"(a0)); } }
struct T { T() {} int a; u16 b, c; bool d, e, f, g; char z[11692]; }; struct S { S() {} char z[11792]; T t; char z1[36024]; void* w; char z2[118]; char b1; char z3[2]; bool b2; }; extern "C" { void* fn_00bc2f30(void*, int, u32); s16 fn_006b3d44(void*, int, u32, int); void fn_006ab828(void*); }
extern "C" void fn_00715118(S* s, u16 k) { T* t; s->b1 = 0; fn_00bc2f30(&s->t, 0, 11704); t = &s->t; t->a = 0; t->b = 1000; t->d = 0; t->e = 0; t->f = 0; t->g = 0; s->t.c = fn_006b3d44(s->w, 31319, k, 1); fn_006ab828(s->w); stub_00714a5c(s); s->b2 = 1;}
