#include "wkc2.h"
struct E { u32 k, v; }; struct S { char p[4148]; u32 n; E e[1]; }; 
extern "C" {
extern "C" E* fn_003972e0(S* s, u32 k) { if (!k) return 0; E* p = s->e; for (u32 n = s->n; n; n--, p++) if (p->k == k) return p; }
}
