#include "wkc2.h"
struct T { T() {} int a; u16 b, c; bool d, e, f, g; char z[36012]; }; struct S { S() {} char z[23496]; T t; void* w; char z2[119]; char b1; char z3[2]; bool b2; }; extern "C" { void* fn_00bc2f30(void*, int, u32); s16 fn_006b76f0(void*, int, u32); void fn_006ab828(void*); }
extern "C" void fn_00715060(S* s, u16 k) { T* t; s->b1 = 0; fn_00bc2f30(&s->t, 0, 36024); t = &s->t; t->a = 0; t->b = 1000; t->d = 0; t->e = 0; t->f = 0; t->g = 0; s->t.c = fn_006b76f0(s->w, 31301, k); fn_006ab828(s->w); s->b2 = 1;}
