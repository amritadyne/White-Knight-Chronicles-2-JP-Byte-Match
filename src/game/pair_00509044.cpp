#include "wkc2.h"
struct T { char p[992]; u64 a:33; u64 f:1; u64 b:30; }; struct S { char p[288]; T t; char q[192]; u64 a:32; u64 g:1; u64 b:31; }; struct E { u32 z[3]; float f; }; inline int B(int v) { return v; } extern "C" void fn_0050abec(T*, float);
extern "C" {
extern "C" void fn_00509044(S* s, E* e) { if (B(s->g) && B(s->t.f)) fn_0050abec(&s->t, e->f); }
}
