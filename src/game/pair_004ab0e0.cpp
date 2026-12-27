#include "wkc2.h"
#include "wkc2.h"
struct E { char* p; int n; }; struct S { int k; char p0[8]; char* a; char p1[4]; int b; char p2[20]; char* c; char p3[4]; int d; };
extern "C" char* fn_004ab0e0(S* s) { int i = s->k - 1; char* r = 0; if (i >= 0) { E t[3] = { { s->a, s->b }, { s->c, s->d } }; E* e = &t[i]; r = e->p + e->n * 64; } return r; }
