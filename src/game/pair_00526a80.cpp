#include "wkc2.h"
struct E { int k, v; }; struct S { char p[3344]; E e[4]; u32 i; };
extern "C" E* fn_00526a80(S* s) { E* e = &s->e[s->i]; if (e->k) return 0; s->i++; if (s->i > 3) s->i = 0; return e; }
