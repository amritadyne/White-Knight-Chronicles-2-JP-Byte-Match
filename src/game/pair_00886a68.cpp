#include "wkc2.h"
#include "wkc2.h"
struct E { s16 z; s16 k; char z0[52]; s16 y, a, x, b; char z2[8]; u8 c; char z3[3]; }; struct S { char z[52]; E e[2]; char z1[68]; u16 n; }; extern "C" void fn_00bc8090(E*);
extern "C" int fn_00886a68(S* s) { for (int i = 0; i < 2; i++) { fn_00bc8090(&s->e[i]); s->e[i].c = 1; } E* p = &s->e[0]; if ((s16)s->n <= 10) p->a = s->n; else p->a = 10; p->b = s->n; p->x = 2; p->y = 2; E* q = &s->e[1]; q->a = 2; q->b = 2; return 1; }
