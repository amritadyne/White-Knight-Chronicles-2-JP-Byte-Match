#include "wkc2.h"
extern "C" struct K { u64 a, b; bool operator!=(const K& o) const { return a != o.a || b != o.b; } }; struct S { char p[31200]; K a; char q[640]; K b; }; extern "C" int fn_006ecf9c(S* s) { return s->a != s->b; }
