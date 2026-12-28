#include "wkc2.h"
typedef vector float vf; struct E { vf a, b, c; }; struct S { u32 t; u32 n; };
extern "C" {
extern "C" int fn_0020814c(S* s, E* o, u32 i) { if (!s->t || s->n <= i) return 0; E* e = &((E*)s->t)[i]; vf a = e->a, b = e->b, c = e->c; o->a = a; o->b = b; o->c = c; return 1; }
}
