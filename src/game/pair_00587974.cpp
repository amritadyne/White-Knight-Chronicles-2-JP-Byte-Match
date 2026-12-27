#include "wkc2.h"
struct E { char p[28]; }; struct Q { int d[8]; u32 n; }; struct R { int a; Q q; }; struct L { R r[64]; u32 n; }; struct T { char p[1088]; E e[64]; int z; L l; }; struct S { T* t; };
extern "C" u32 fn_00587974(S* s, u32 i, E** o) { T* t = s->t; L* l = &t->l; if (i < l->n) { Q* r = &l->r[i].q; if (r->n) { u32 c = 0; for (u32 j = 0; j < r->n; j++) { int d = r->d[j]; if (d >= 0) { o[j] = &t->e[d]; c++; } } return c; } } return 0; }
