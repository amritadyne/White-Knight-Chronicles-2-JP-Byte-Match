#include "wkc2.h"
struct M { char p[14228]; bool a; char q[1774]; bool b; }; struct S { char p[36]; M* m; char q[1190]; short k; char r[911]; bool a; bool b; }; struct W { char p[404]; u32 id; }; struct R { char p[72]; u32 x; }; extern "C" { void fn_0004fe48(W*, u32, int); void fn_0004fb48(W*, u32, int, float, float, float, int); R* fn_0004ccf0(W*, u32, int); void fn_006cef24(M*, short, void*); }
extern "C" {
extern "C" void fn_00797f4c(S* s, W* w) {  u32 id = w->id; M* m = s->m; if (s->a && !s->m->a) { s->b = 1; s->a = 0; R* r = fn_0004ccf0(w, id, 2322); fn_006cef24(s->m, s->k, &r->x); } if (s->b && s->m->b) { s->b = 0; fn_0004fe48(w, id, 2322); fn_0004fb48(w, id, 2322, 0.0f, 1.0f, 0.3f, 4); }  }
}
