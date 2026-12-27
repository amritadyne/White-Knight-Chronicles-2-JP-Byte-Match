#include "wkc2.h"
struct E { char q[192]; E* p; E* n; int z[2]; }; struct S { char p[452]; E* e; char q[828]; E* t; };extern "C" u16 __attribute__((noinline)) stub_00524d9c(s64 x) { u16 r; asm volatile("" : "=r"(r) : "r"(x)); return r; }

extern "C" void fn_005250ac(S* s, s64 id) { if ((int)id != -1) { u16 i = stub_00524d9c(id); E* e = &s->e[i]; e->n->p = e->p; e = &s->e[i]; e->p->n = e->n; s->t->p = &s->e[i]; s->t = &s->e[i]; } }
