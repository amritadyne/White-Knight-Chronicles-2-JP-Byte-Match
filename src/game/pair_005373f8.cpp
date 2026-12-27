#include "wkc2.h"
#include "wkc2.h"
struct X { virtual void a(); virtual void b(); }; struct S { char p0[4]; int on; int b; X* a[16]; char p1[1]; bool f; char p2[6]; int k; };
extern "C" void fn_005373f8(S* s) { if (s->on) { s->on = 0; for (int i = 0; i < 16; i++) if (s->a[i]) { if (4 != i) s->a[i]->b(); s->a[i] = 0; }} s->b = 0; s->f = 0; s->k = 16; }
