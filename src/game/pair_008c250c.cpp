#include "wkc2.h"
struct E { int p[4]; long z; }; struct T { char p[404]; u32 k; }; struct S { S() {} char p[272]; T t; char q[4204]; E* e; u32 cur; int t0; }; extern "C" void fn_008275c8(void*, u32, u32, int);
extern "C" void fn_008c250c(S* s, u32 x) { T* t; if (x != s->cur) if (s->e) { s->cur = x; s->t0 = 0; s->e->z = 0;} t = &s->t; fn_008275c8(t, t->k, x, 180);}
