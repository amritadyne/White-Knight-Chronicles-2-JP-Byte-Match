#include "wkc2.h"
struct S { u8 a : 1, b : 1, c : 1, d : 1, z : 4; }; struct E { int z; int k; int v; };
extern "C" void fn_000fa8c4(S* s, E* e) { switch (e->k) { case 51000: s->a = 1; s->b = e->v == 0; break; case 51001: s->c = 1; s->d = e->v == 0; break; } }
