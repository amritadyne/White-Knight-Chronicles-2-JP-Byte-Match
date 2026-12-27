#include "wkc2.h"
struct E { char p[404]; void* r; }; struct S { char p[116]; u32 a, b, c; char q[84]; u32 z : 1; bool f : 1; u32 y : 30; }; extern "C" void fn_00bc89e0(void*, void*, u32); 
extern "C" void fn_008b7e94(S* s, E* e) { if (e) { void* r = e->r; if (s->f) { s->f = false; for (u32 i = 0; i < 8; i++) { fn_00bc89e0(e, r, s->a + i); fn_00bc89e0(e, r, s->c + i); } fn_00bc89e0(e, r, s->b); } } }
