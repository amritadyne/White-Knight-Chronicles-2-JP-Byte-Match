extern "C" void stub_any();
#include "wkc2.h"
struct H_00b2a16c { u16 n; }; struct M_00b2a16c { u16 m; }; struct E_00b2a16c { u32 a; u16 b, c; u32 d, e; };
void f_00b2a16c(H_00b2a16c* h, E_00b2a16c* e, u16* o, E_00b2a16c* w, M_00b2a16c* m) { u32 k = 0; u32 n = h->n; for (u32 i = 0; i < n; i++, e++) if ((e->c & m->m) == 0) { *w = *e; w++; k++; } *o = k; }
// as ._Z10f_00b2a16cP10H_00b2a16cP10E_00b2a16cPtS2_P10M_00b2a16c 00b2a16c
