#include "wkc2.h"
struct E { int a, on; char z[24]; }; struct S { E* b; E* z; E* e; }; struct I { E* p; }; typedef void (*FN)(void*, I*);
extern "C" void fn_005a1b8c(S* s, void* a, FN f) { for (E* e = s->b; e < s->e; e++) if (e->on) { I i = { e }; f(a, &i); } }
