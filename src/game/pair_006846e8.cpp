#include "wkc2.h"
struct E { char p[404]; void* r; }; struct S { char p[128]; u32 n; char q[128]; u32 z : 3; bool f : 1; u32 y : 28; }; extern "C" int fn_0004e0d4(void*, void*, u32, int); extern "C" float fn_0004df8c(void*, void*, u32); 
extern "C" int fn_006846e8(S* s, E* e) { if (e && s->f) { void* r = e->r; return fn_0004e0d4(e, r, s->n, 1) && fn_0004df8c(e, r, s->n) > 0.0f; } return 0; }
