#include "wkc2.h"
struct T { char z[404]; u32 h; }; struct P { char z[272]; T t; }; struct S { char z[36]; P* p; char z1[84]; int i; };
extern "C" { void fn_00bc8e70(T*, u32, u32, float, float, float, float);
extern "C" void fn_0092f144(S* s, float a, float b, float c, float d) { T* t = &s->p->t; u32 h = t->h; fn_00bc8e70(t, h, s->i, a, b, c, d); fn_00bc8e70(t, h, s->i + 1, a, b, c, d); } }
