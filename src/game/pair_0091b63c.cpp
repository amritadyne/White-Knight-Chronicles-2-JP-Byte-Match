#include "wkc2.h"
extern "C" { void fn_00bc89e0(void*, void*, u32); }
struct S { char p[120]; u32 a, b, c, d; bool on; }; struct W { char p[404]; u32 v; };
static inline void rel(u32 w, u32 v, u32& b, int n) { for (int i = 0; i < n; i++) fn_00bc89e0((void*)w, (void*)v, b + i); }
extern "C" int fn_0091b63c(S* s, u32 w) { if (w != 0) { u32 v = ((W*)w)->v; if (!s->on) return 1; fn_00bc89e0((void*)w, (void*)v, s->a); rel(w, v, s->b, 2); rel(w, v, s->c, 6); rel(w, v, s->d, 2); s->on = false; return 1; } return 0; }
