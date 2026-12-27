#include "wkc2.h"
struct T { int a; u16 b; char q[2]; bool c, d, e, f; char p[30504]; void clr() { __builtin_memset(this, 0, sizeof(T)); b = 1000; a = 0; c = 0; d = 0; e = 0; f = 0; } }; struct S { char p[36]; T t; };
extern "C" void fn_006ee268(S* s) { s->t.clr(); }
