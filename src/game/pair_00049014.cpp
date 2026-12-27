#include "wkc2.h"
struct P { char p[52]; void* v; }; struct E { P* p; int z; u16 n; }; struct T { E* e; }; struct L { u16 h; u16 y; int w[2]; T* t; E* first() { if (!h) return 0; return &t->e[h - 1]; } E* next(E* p) { if (!p->n) return 0; return &t->e[p->n - 1]; } }; struct S { char p[12]; L l; };
extern "C" void fn_00049014(S* s, void* v) { L* l = &s->l; for (E* e = l->first(); e; e = l->next(e)) if (e->p) e->p->v = v; }
