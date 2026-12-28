#include "wkc2.h"
struct O { u32 z[2]; u32 k; }; struct LL { O** d; int n; }; struct S { char p[28]; bool on; char q[3]; u32 a; LL l; }; extern "C" { void fn_00bc3c80(u32); void fn_00bc3c90(u32, O*); }
extern "C" {
extern "C" void fn_00098950(S* s, u32 a) { if (s->on) return; s->a = a; fn_00bc3c80(a); s->on = 1; LL* l = &s->l; for (int i = 0, n = l->n; i < n; i++) { O* o = l->d[i]; if (!o->k) fn_00bc3c90(s->a, o); } }
}
