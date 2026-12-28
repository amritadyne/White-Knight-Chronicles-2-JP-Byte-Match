// flags: -O2
#include "wkc2.h"
struct E { u16 h; int a, b; };
struct Sr { int z[4]; int o16; int z2[3]; int o32; int n36; int z3[2]; int o48; int z4[3]; E e[3]; };
struct D { char* a; char* b; char* c; int n; u16 h[3]; int x[3]; int y[3]; };
extern "C" void fn_00b5b088(Sr* s, D* d) { d->n = s->n36; const E* e = &s->e[0]; d->h[0] = e->h; d->x[0] = e->a; d->y[0] = e->b; const E* f = &s->e[1]; unsigned long long h__ = (u32)f; d->h[1] = f->h; d->x[1] = ((const E*)(u32)h__)->a; d->y[1] = ((const E*)(u32)h__)->b; const E* g = &s->e[2]; d->h[2] = g->h; d->x[2] = g->a; d->y[2] = g->b; char* p = (char*)s + s->o16; d->a = p; d->c = p + s->o32; d->b = p + s->o48; }
