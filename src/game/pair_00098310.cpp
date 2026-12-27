#include "wkc2.h"
#include "wkc2.h"
struct B { u32 a, b, on; }; struct L { B** a; int n; }; struct S { char z[28]; bool on; u32 p; L l; }; extern "C" { void fn_00bc3c70(u32, B*); void fn_00bc3a10(u32); }
extern "C" void fn_00098310(S* s) { if (s->on && s->p) { L* l = &s->l; int n = l->n; for (int i = 0; i < n; i++) { B* b = l->a[i]; if (b->on) fn_00bc3c70(s->p, b); } fn_00bc3a10(s->p); s->p = 0; s->on = 0; } }
