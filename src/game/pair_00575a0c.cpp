#include "wkc2.h"
extern "C" struct B { char c[80]; int n; void put(char x) { c[n++] = x; } }; struct K { char p[20852]; B b; }; struct S { K* k; }; extern "C" void fn_00575a0c(S* s, char c) { s->k->b.put(c); }
