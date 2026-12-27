#include "wkc2.h"
struct E { int a[19]; }; struct L { E e[32]; int n; void add(const E* o) { e[n] = *o; n++; } void add(const E& o) { e[n] = o; n++; } }; struct S { char p[139688]; L l; };
extern "C" void fn_0055edf0(S* s, const E* e) { s->l.add(e); }
