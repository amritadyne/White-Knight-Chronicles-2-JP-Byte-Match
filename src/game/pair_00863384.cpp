#include "wkc2.h"
struct T1 { char p[56]; short a, b, c, d; char q[8]; u8 on; char r[3]; void set(u16 n) { b = n > 9 ? 10 : n; d = n; } }; struct P { char p[4380]; int k; }; struct S { char p[48]; P* m; T1 t; char q[28]; u32 z0 : 8; bool a : 1; u32 z1 : 2; bool b : 1; u32 z2 : 6; bool c : 1; bool d : 1; u32 z3 : 12; char r[2400]; u16 k0; char u[6]; u16 k1; char v[10]; u16 k2; }; extern "C" void fn_00bc8090(void*);
extern "C" {
extern "C" void fn_00863384(S* s) { T1* t = &s->t; fn_00bc8090(t); t->on = 1; t->a = 2; t->c = 2; if (!s->a) { u16 k = s->k0; if (s->c) { if (s->d) k = s->k1; } else if (s->m->k != 1 && !s->b) k = s->k1; t->set(k); } else t->set(s->k2); }
}
