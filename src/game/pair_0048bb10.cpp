#include "wkc2.h"
struct E { char p[52]; }; struct S { char p[36]; E* a; char q[12]; E* b; char r[12]; int k; };
extern "C" E* fn_0048bb10(S* s, int i) { E* p = 0; switch (s->k) { case 3: p = s->a; break; case 4: p = s->b; break; } if (p) p += i; return p; }
