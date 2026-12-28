#include "wkc2.h"
struct E { u32 id; u32 y; }; struct T { u32 z; E* e; u16 n; }; struct P { u32 z[3]; u32 k; }; struct O1 { char p[8]; char* q; }; struct M { char p[76]; void* a; char r[192]; O1* o; }; struct S { char p[40]; M* m; }; extern "C" { int fn_00bc90b0(void*, u32, int); u16 fn_00bc90c0(void*, u32, int, int); } extern "C" static T* __attribute__((noinline)) stub_00883004(u32 p0) { T* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
 inline E* at(T* t, u16 i) { return i < t->n ? &t->e[i] : 0; }
extern "C" {
extern "C" int fn_00883044(S* s, P* p) { if (!p) return 0; T* t = stub_00883004(p->k); if (!t) return 0; void* c = s->m->o->q + 108; void* m = s->m->a; u16 i = 0; E* e = at(t, i++); while (e) { if (!fn_00bc90c0(c, fn_00bc90b0(m, e->id, 1), 0, 0)) return 0; e = at(t, i++); } return 1; }
}
