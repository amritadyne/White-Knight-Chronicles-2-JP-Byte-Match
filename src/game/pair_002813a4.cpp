#include "wkc2.h"
struct T { char p[8]; u32 a, b, c; char q[12]; vec v; char r[16]; bool f; }; struct P { char p[3856]; T t; }; struct S { P* p; u32 z; u32 a; float b; }; struct M { u32 a; float b; vec v; char q[0]; bool f; }; extern "C" static void __attribute__((noinline)) stub_00281358(P* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" void fn_002813a4(S* s, const M* m) { s->a = m->a; s->b = m->b; P* p = s->p; T* t = &p->t; stub_00281358(p); t->f = m->f; t->c = 0; t->a = 2; t->b = 2; t->v = m->v; }
}
