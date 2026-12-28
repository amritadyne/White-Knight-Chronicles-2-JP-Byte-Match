#include "wkc2.h"
struct E { u32 k; u32 z[4]; }; struct A { char p[290]; u16 n; E*** e; }; struct F { virtual void go(u32, E*, void (*)(), int); }; extern "C" void fn_002d29f4();
extern "C" {
extern "C" u32 fn_002bddc4(void*, A* a, F* f) { for (u32 i = 0; i < a->n; i++) { E* e = &(**a->e)[i]; f->go(e->k, e, fn_002d29f4, 0); } return (u32)(a->n); }
}
