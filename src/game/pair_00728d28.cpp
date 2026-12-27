#include "wkc2.h"
struct Q { char p[16]; u16 n; }; extern "C" Q* fn_006ab998(void*); struct T { char p[58]; u16 a; u16 z; u16 b; }; struct S { char p[36]; void* q; int z[2]; T t; };
extern "C" void fn_00728d28(S* s) { T* t = &s->t; Q* q = fn_006ab998(s->q); int n = 6; if (q->n <= 5) n = q->n; t->a = n; t->b = q->n; }
