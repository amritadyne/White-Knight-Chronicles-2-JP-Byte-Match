#include "wkc2.h"
struct P { char p[1460]; float a, b, c; char q[20]; float d, e; }; struct G { char q[136]; P* p; }; struct S { char p[64]; float a, b, c; };
extern G* g_014fae3c; 
extern "C" int fn_005c94a4(S* s) { int r = 0; P* p = g_014fae3c->p; if (p) { s->a += p->a; if (s->a >= p->b) s->a = p->b; s->b += s->a; if (s->b >= p->c) { s->b = p->c; r = 1; s->c += p->d; if (s->c >= p->e) s->c = p->e; } } return r; }
