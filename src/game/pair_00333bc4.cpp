#include "wkc2.h"
struct K { u32 a, b; u16 c, d; }; struct E { u32 k; K v; }; struct S { char p[16692]; E e[16]; };
extern "C" {
extern "C" int fn_00333bc4(S* s, u32 k, K* o) { for (u32 i = 0; i < 16; i++) { E* e = &s->e[i]; if (e->k == 0) { int z_ = 0; e->v.a = z_; e->v.b = z_; *(u32*)&e->v.c = z_; e->k = k; if (o) e->v = *o; return 1; } } return 0; }
}
