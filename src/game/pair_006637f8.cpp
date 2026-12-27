#include "wkc2.h"
struct E { E() {} signed char z[16]; s16 a, b, c, d; char z1[8]; u8 e; char z2[3]; }; struct E2 { signed char z[56]; }; struct T { T() {} char z[56]; s16 a, b, c, d; char z1[8]; u8 e; char z2[3]; }; struct S { char z[40]; T t[2]; signed char z1[56]; int n; }; extern "C" { void fn_00046278(T*);
extern "C" void fn_006637f8(S* s) { T* t = s->t; for (int i = 0; 2 > i; i++, t++) { fn_00046278(t); if (i <= 0) { int n = s->n; u32 m = 10; if (9 >= n) m = n; t->b = m; t->e = 1; t->d = n; t->a = 2; t->c = 2;} } } }
