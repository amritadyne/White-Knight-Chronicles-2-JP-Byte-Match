#include "wkc2.h"
struct I { u32 k; u32 v; u32 z[3]; }; struct H { I* i; }; struct Q { H* h; }; struct S { char p[290]; u16 n; Q* q; }; struct O { u32 k; u32* v; void* f; u32 z; }; extern "C" char fn_000ef364[];
extern "C" {
u16 fn_002c1e84(void* t, S* s, O* o) { u32 n = s->n; if (n) { I* it = s->q->h->i; for (int i = 0; i < n; i++, it++, o++) { o->z = 0; o->v = &it->v; o->f = fn_000ef364; o->k = it->k; } } return n; }
}
