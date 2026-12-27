#include "wkc2.h"
struct X { int a; }; struct Q { char p[108]; X x; int y; u16 k; X* get() { return k == 2 ? &x : 0; } }; struct T { char p[508]; Q* q; }; struct S { int z; T* t; };
extern "C" int fn_00324088(S* s) { Q* q = s->t->q; if (!q) return 0; X* x = q->get(); if (!x) return 0; return x->a == 96; }
