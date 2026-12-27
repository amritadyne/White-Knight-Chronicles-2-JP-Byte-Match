#include "wkc2.h"
struct E { char p[404]; void* r; }; struct S { char p0[120]; u32 p; }; extern "C" void fn_00bc89e0(void*, void*, u32); 
extern "C" void fn_008d9b9c(S* s, E* e) { if (e) { void* r = e->r; if (s->p) { for (int i = 1; i >= 0; i--) fn_00bc89e0(e, r, s->p + i); } s->p = 0; } }
