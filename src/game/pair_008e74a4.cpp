#include "wkc2.h"
struct M { char p[4372]; u8 on; }; struct S { char p[40]; M* m; char q[86]; bool a, b; }; struct W { char p[404]; u32 id; }; struct E { u32 z; void* k; }; extern "C" { void fn_00bc8110(W*, u32, int, int, int); void fn_008df908(M*, void*, int); void fn_008df864(M*, void*, int); }
extern "C" {
extern "C" int fn_008e74a4(S* s, int k, W* w, E* e) { if (!w) return 1; u32 id = w->id; if (s->a) { fn_00bc8110(w, id, 121, 1, 0); s->a = 0; fn_008df908(s->m, e->k, 0); return 1; } if (s->b) { fn_00bc8110(w, id, 121, 1, 0); s->b = 0; fn_008df864(s->m, e->k, 0); return 1; } s->m->on = 1; return 5; }
}
