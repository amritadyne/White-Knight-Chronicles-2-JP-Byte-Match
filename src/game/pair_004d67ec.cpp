#include "wkc2.h"
enum ZE1_ { ZE1__a = 0, ZE1__b = 0xffffffffu };

enum ZE0_ { ZE0__a = 0, ZE0__b = 0xffffffffu };

struct O { char p[208]; struct D { char q[36]; u32 on; char r[120]; u32 a; u32 b; } d; }; struct S { u32 z[2]; O* o[8]; u32 n; }; struct T { ZE1_ b; ZE0_ a; void* f; u32 d; }; extern "C" { extern void* g_004d67ec_0; void fn_000efd70(); void fn_004dba30(O*); void fn_000c39b0(S*); void fn_00bc4590(void*); void fn_00bc45a0(void*, T*, u32); void fn_00bc45b0(void*); void fn_004d67ec(S* s) { for (u32 i = 0; i < s->n; i++) fn_004dba30(s->o[i]); T t[8]; int c = 0; for (u32 i = 0; i < s->n; i++) { O::D* d = &s->o[i]->d; u32 a = d->a; u32 b = d->b; if (a && d->on) { T* p = &t[c]; p->b = (ZE1_)(b); p->a = (ZE0_)(a); p->f = (void*)&fn_000efd70; p->d = 0; c++; } } if (c) { void* g = g_004d67ec_0; fn_00bc4590(g); fn_00bc45a0(g, t, c); fn_00bc45b0(g); } fn_000c39b0(s); } }
