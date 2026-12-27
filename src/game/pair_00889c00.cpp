#include "wkc2.h"
struct E { char p[404]; void* r; }; struct P { char p[304]; E e; }; struct S { char q[36]; P* p; char r[232]; u32 z : 1; bool w : 1; u32 x : 30; char t[348]; u16 h; }; extern "C" void fn_00bc86b0(void*, void*, int, int); extern "C" void fn_00bc8da0(void*, void*, int, int, u16); 
extern "C" void fn_00889c00(S* s) { E* e = &s->p->e; void* r = e->r; s->w = 0; fn_00bc86b0(e, r, 714, 0); if (s->h) { fn_00bc8da0(e, r, 714, 3, s->h); s->h = 0; } }
