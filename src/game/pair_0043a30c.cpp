#include "wkc2.h"
struct E { int k, v; }; struct Q { char p[72]; E e[3]; }; struct S { int z; Q* q; };
extern "C" E* fn_0043a30c(S* s, u16 k) { Q* q = s->q; if (q) for (int i = 0; i < 3; i++) if (q->e[i].k == k) return &q->e[i]; return 0; }
