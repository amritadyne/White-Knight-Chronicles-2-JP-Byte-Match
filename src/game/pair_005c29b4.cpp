#include "wkc2.h"
struct T { char p[53640]; int n; void clr() { __builtin_memset(this, -1, sizeof(T)); n = 0; } }; struct S { char p[54428]; T t; };
extern "C" void fn_005c29b4(S* s) { s->t.clr(); }
