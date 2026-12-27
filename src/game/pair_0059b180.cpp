#include "wkc2.h"
struct E { int a, on; char z[24]; }; struct S { E* b; E* z; E* e; }; struct I { E* p; }; typedef void (*FN)(void*, void*, I*);
extern "C" void fn_0059b180(S* s, void* a, void* b, FN f) { for (E* e = s->b; e < s->e; e++) if (e->on) { I i = { e }; f(a, b, &i); } }
