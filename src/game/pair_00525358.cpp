#include "wkc2.h"
struct E { char p[64]; E* a; E* b; E* c; E* d; char q[16]; }; struct M { char p[48]; E* e; char q[300]; E h; }; extern "C" static u16 __attribute__((noinline)) stub_00524dc4(s64 p0) { u16 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" void fn_00525358(M* m, s64 k) { if ((int)k == -1) return; u16 i = stub_00524dc4(k); m->e[i].b->a = m->e[i].a; m->e[i].a->b = m->e[i].b; m->e[i].d->c = m->e[i].c; m->e[i].c->d = m->e[i].d; m->e[i].c = &m->h; m->e[i].d = m->h.d; m->h.d->c = &m->e[i]; m->h.d = &m->e[i]; }
}
