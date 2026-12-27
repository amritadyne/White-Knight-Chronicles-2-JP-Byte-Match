#include "wkc2.h"
#include "wkc2.h"
struct O { char z[44]; u32 k : 12; u32 z1 : 20; }; struct N { O* o; int z; u16 next; u16 z1; }; struct T { N* base; }; struct L { u16 i; char z[10]; T* t; N* get(u16 i) { if (!i) return 0; return &t->base[i - 1]; } }; struct S { char z[16]; L l; };
extern "C" O* fn_00049098(S* s, u32 k) { L* l = &s->l; for (N* n = l->get(l->i); n; n = l->get(n->next)) if (n->o->k == k) return n->o; return 0; }
