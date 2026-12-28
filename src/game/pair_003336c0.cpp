#include "wkc2.h"
struct D { u32 a, b; u16 c, d; }; struct E { u32 k, v; D d; bool f; char z[3]; }; struct S { char p[16948]; E e[5]; };
extern "C" {
extern "C" int fn_003336c0(S* s, u32 k, bool f, u32 v, const D* d) { for (int i = 0; i < 5; i++) { E* e = &s->e[i]; if (e->k == 0) { e->k = k; e->v = v; e->f = f; e->d = *d; return 1; } } return 0; }
}
