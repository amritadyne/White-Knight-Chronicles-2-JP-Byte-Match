#include "wkc2.h"
struct S { char p[4528]; u64 a : 43, f : 1, b : 20; }; struct A { char p[8]; void* b; }; struct G { char p[108]; A* a; }; extern G* g_005f2d18_0; extern "C" int fn_00383f18(void*);
extern "C" int fn_005f2d18(S* s) { if ((int)s->f) return 0; s->f = fn_00383f18(g_005f2d18_0->a->b); return s->f; }
