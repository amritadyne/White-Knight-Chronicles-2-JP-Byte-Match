#include "wkc2.h"
struct E { char p[404]; void* r; }; struct S { char p[300]; u32 a, b, c; char q[116]; union { struct { u32 z : 1; bool f : 1; u32 y : 30; }; struct { u16 h0, h; }; }; }; extern "C" void fn_00bc89e0(void*, void*, u32); 
extern "C" int fn_008c605c(S* s, E* e) { if (s->f && e) { void* r = e->r; fn_00bc89e0(e, r, s->a); for (u32 i = 0; i < 10; i++) fn_00bc89e0(e, r, s->b + i); for (int i = 0; i < (int)s->h; i++) fn_00bc89e0(e, r, s->c + i); return 1; } return 0; }
