#include "wkc2.h"
struct E { char p[404]; void* r; }; struct S { char p[288]; u32 a, b, c, d; char q[1052]; u32 z : 1; bool f : 1; u32 y : 30; }; extern "C" void fn_00053060(void*, void*, u32); 
extern "C" void fn_0069f5bc(S* s, E* e) { if (e) { void* r = e->r; if (s->f) { for (int i = 2; i >= 0; i--) fn_00053060(e, r, s->a + i); for (int i = 1; i >= 0; i--) { fn_00053060(e, r, s->b + i); fn_00053060(e, r, s->c + i); } fn_00053060(e, r, s->d); s->f = false; } } }
