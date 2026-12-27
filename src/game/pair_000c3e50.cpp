#include "wkc2.h"
struct T { int v[32]; u32 m; }; struct S { char p[10]; u16 cur; T t[4]; };
extern "C" int fn_000c3e50(S* s, int i, int v) { if (i > 31) return 0; T* t = &s->t[s->cur]; t->v[i] = v; t->m |= 1 << i; return 1; }
