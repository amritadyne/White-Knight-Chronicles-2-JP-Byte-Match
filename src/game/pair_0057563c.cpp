#include "wkc2.h"
struct V4 { int a, b, c, d; }; struct V3 { int a, b, c; }; struct E { V4 a; V3 b; }; struct K { char p[22328]; E e[4]; }; struct S { K* k; };
extern "C" void fn_0057563c(S* s, int i, const E* o) { s->k->e[i] = *o; }
