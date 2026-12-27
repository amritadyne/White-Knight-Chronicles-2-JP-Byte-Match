#include "wkc2.h"
struct E { char p[404]; void* r; }; struct P { char p[8]; E e; }; struct S { char q[36]; P* p; char r[156]; u32 z : 1; bool w : 1; u32 x : 30; char t[16]; u16 h; }; extern "C" void fn_0004e738(void*, void*, int, int); extern "C" void fn_0004dbfc(void*, void*, int, int, u16); 
extern "C" void fn_006750b4(S* s) { E* e = &s->p->e; void* r = e->r; s->w = 0; fn_0004e738(e, r, 1306, 0); if (s->h) { fn_0004dbfc(e, r, 1306, 3, s->h); s->h = 0; } }
