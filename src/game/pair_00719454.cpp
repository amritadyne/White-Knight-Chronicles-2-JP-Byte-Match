#include "wkc2.h"
#include "wkc2.h"
struct T { T() {} char z[56]; s16 a, b, c, d; char z1[8]; u8 e; char z2[3]; }; struct S { char z[48]; T t[2]; }; struct M { char z[43311]; u8 a, b; char z1[2562]; u8 c; }; extern "C" void fn_00046278(T*);
extern "C" void fn_00719454(S* s) { T* t = s->t; for (int i = 0; 2 > i; i++, t++) { fn_00046278(t); if (i <= 0) { M* m = (M*)s; t->e = 1; if (m->a) { t->b = 2; t->d = 2; } else if (m->b || m->c) { t->b = 3; t->d = 3; } else { t->b = 4; t->d = 4; } } } }
