extern "C" void stub_any();
#include "wkc2.h"
struct H { u16 n; }; struct M { u16 m; }; struct E { u32 a; u16 b, c; u32 d, e; };
void f(H* h, E* e, u16* o, E* w, M* m) { u32 k = 0; u32 n = h->n; for (u32 i = 0; i < n; i++, e++) if ((e->c & m->m) == 0) { *w = *e; w++; k++; } *o = k; }
// as ._Z1fP1HP1EPtS2_P1M 00b2a16c
