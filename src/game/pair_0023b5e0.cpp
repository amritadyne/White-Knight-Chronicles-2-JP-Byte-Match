#include "wkc2.h"
#include "wkc2.h"
struct F { float t; char z[32]; }; struct S { char p0[30140]; char q[4]; char p1[868]; F e[10]; char p2[21]; u8 n; };
extern "C" void fn_002353c4(void*);
extern "C" void fn_0023b5e0(S* s, float dt) { fn_002353c4(s->q); int n = s->n; for (int i = 0; i != n; i++) if (s->e[i].t > 0) { s->e[i].t -= dt; if (s->e[i].t < 0) s->e[i].t = 0; } }
