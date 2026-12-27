#include "wkc2.h"
struct E { int z[2]; u32 f; int y[2]; }; struct H { E* e; }; struct S { char p[1636]; u16 n; u16 m; int z; H* h; E* at(u16 i) { return h->e ? &h->e[i] : 0; } };
extern "C" int fn_001ce6fc(S* s, u32 m) { if (m == 1023) return s->n; u16 c = 0; for (u16 i = 0; i < s->n; i++) if (s->at(i)->f & m) c++; return c; }
