#include "wkc2.h"
struct B { u8 a[6]; void clr() { a[0] = 0; a[1] = 0; a[2] = 0; a[3] = 0; a[4] = 0; a[5] = 0; } }; struct T { char p[352]; }; struct S { char p[857264]; T t; B a, b; }; extern "C" void fn_00140f14(void*);
extern "C" void fn_000fd9e8(S* s) { fn_00140f14(&s->t); s->a.clr(); s->b.clr(); }
