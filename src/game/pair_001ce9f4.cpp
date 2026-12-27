#include "wkc2.h"
struct E { int z[2]; u16 k; u16 y; int x[2]; }; struct H { E* e; }; struct S { char p[1568]; u16 n; u16 m; int z; H* h; E* at(u16 i) { return h->e ? &h->e[i] : 0; } };
extern "C" int fn_001ce9f4(S* s, u16 k) { u16 c = 0; for (u16 i = 0; i < s->n; i++) if (s->at(i)->k == k) c++; return c; }
