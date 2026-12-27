#include "wkc2.h"
struct E { char p[404]; void* r; }; struct P { char p[304]; E e; }; struct S { char q[36]; P* p; char r[496]; u32 p1 : 1; bool w : 1; u32 z : 2; u32 x : 4; u32 y : 24; char t[24]; u16 h; }; extern "C" void fn_00bc86b0(void*, void*, int, int); extern "C" void fn_00bc8da0(void*, void*, int, int, u16);
extern "C" void fn_00882b2c(S* s) { E* e = &s->p->e; void* r = e->r; s->w = 0; s->x = 0; fn_00bc86b0(e, r, 561, 0); if (s->h) { fn_00bc8da0(e, r, 561, 3, s->h); s->h = 0; } }
