#include "wkc2.h"
struct E { char p[404]; void* r; }; struct S { char p[916]; u32 a, b, c, d; char q[224]; u32 z : 1; bool f : 1; u32 y : 30; }; extern "C" void fn_00053060(void*, void*, u32); 
extern "C" void fn_00610004(S* s, E* e) { void* r = e->r; if (s->f) { s->f = false; fn_00053060(e, r, s->a); for (u32 i = 0; i < 5; i++) fn_00053060(e, r, s->b + i); for (u32 i = 0; i < 21; i++) fn_00053060(e, r, s->c + i); for (u32 i = 0; i < 3; i++) fn_00053060(e, r, s->d + i); } }
