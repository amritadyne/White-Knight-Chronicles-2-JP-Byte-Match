#include "wkc2.h"
struct T4 { char p[56]; u16 a, b, c, d; char q[8]; u8 f; char r[3]; }; struct S { char p[92]; T4 t; T4 u; char q[70]; short n; }; extern "C" void fn_00046278(T4*);
extern "C" {
extern "C" int fn_0063a040(S* s) { fn_00046278(&s->t); fn_00046278(&s->u); s->t.f = 1; if (s->n <= 10) s->t.b = s->n; else s->t.b = 10; s->t.c = 2; s->t.a = 2; s->t.d = s->n; return 1; }
}
