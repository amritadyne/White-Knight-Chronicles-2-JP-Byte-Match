#include "wkc2.h"
struct E { int k, v; }; struct RV { E* p; }; struct S { char z[12]; E* e; u16 z1, n; int f; }; 
extern "C" E* fn_0045d548(S* s, int k) { RV r; r.p = 0; if (s->f < 0) for (u16 i = 0; i < s->n; i++) if (s->e[i].k == k) { r.p = &s->e[i]; return *(E**)&r; } return *(E**)&r; }
