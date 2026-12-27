#include "wkc2.h"
extern "C" { void fn_00bc8090(void*); struct T { char p[28]; u32 a; char q[24]; u16 b, c, d, e; char r[8]; bool on; }; struct S { char p[40]; T t; };
extern "C" int fn_008e7ccc(S* s) { T* t = &s->t; fn_00bc8090(t); t->a = 32; t->on = true; t->b = 1; t->d = 1; t->c = 6; t->e = 6; return 1; } }
