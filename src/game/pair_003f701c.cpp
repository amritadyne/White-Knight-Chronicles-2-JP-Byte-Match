#include "wkc2.h"
struct E { char p[32]; int k; int y; }; struct P { char p[9916]; E e[24]; u16 n; }; struct S { int z[2]; P* p; };
extern "C" E* fn_003f701c(S* s, int k) { P* p = s->p; if (p) { for (u16 i = 0; i < p->n; i++) if (p->e[i].k == k) return &p->e[i]; } return 0; }
