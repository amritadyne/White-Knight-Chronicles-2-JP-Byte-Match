#include "wkc2.h"
struct E { int k, v; }; struct S { char z[12]; E* e; u16 z1, n; int f; }; 
struct Ptr;
typedef E* Q;
struct Ptr { E* p; operator E*() const { return p; } };
extern "C" Q fn_0045d548(S* s, int k) {
Ptr r; r.p = 0; if (s->f < 0) for (u16 i = 0; s->n > i; i++) if (s->e[i].k == k) { r.p = &s->e[i]; return *(Q*)&r; } return *(Q*)&r;
}
