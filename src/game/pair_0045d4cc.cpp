#include "wkc2.h"
static inline bool is(int a, int b) { return a == b; } struct E { int k, v[2]; }; struct RV { E* p; }; struct S { char z[4]; E* e; u16 z1, n; char z2[8]; int f; }; 
extern "C" E* fn_0045d4cc(S* s, int k) { RV r; r.p = 0; if (s->f < 0) for (u16 i = 0; i < s->n; i++) if (k == s->e[i].k) { r.p = &s->e[i]; return *(E**)&r; } return *(E**)&r; }
