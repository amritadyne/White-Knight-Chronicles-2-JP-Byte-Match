#include "wkc2.h"
struct E { char p[84]; u16 nx; char q[2]; }; struct PL { u16 h; u16 y; u32 z[2]; E** p; E* at(u16 i) { if (!i) return 0; return &(*p)[i - 1]; } }; struct S { char p[20]; PL l; }; struct G { u32 z; void* x; }; extern "C" { extern G* g_00323c84_0; void fn_00170c90(void*, E*); }
extern "C" {
extern "C" int fn_00323c84(S* s) { void* x = g_00323c84_0->x; PL* l = &s->l; for (E* e = l->at(l->h); e; ) { E* n = l->at(e->nx); fn_00170c90(x, e); e = n; } return 1; }
}
