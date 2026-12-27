#include "wkc2.h"
#define RT E*
struct E { int z[2]; u16 k; u16 x; int y; u16 n; }; struct T { E* e; }; struct L { u16 h; u16 y; int w[2]; T* t; RT first() { return h ? (RT)&t->e[h - 1] : 0; } RT next(E* p) { return p->n ? (RT)&t->e[p->n - 1] : 0; } }; struct S { char p[1528]; L l; };
extern "C" int fn_001d055c(S* s, u16 k) { int n = 0; L* l = &s->l; for (RT i = l->first(); i; i = l->next((E*)i)) { E* e = (E*)i; if (e->k == k) n++; } return (u16)n; }
