#include "wkc2.h"
#include "wkc2.h"
typedef void* P;
extern "C" { void fn_00bc3c70(P, P); void fn_00bc3a10(P); void fn_00bc3c80(P); void fn_00bc3c90(P, P); void fn_00bc3a20(P); void fn_00bc3a40(P); P fn_00096b70(); }
struct S { char z[28]; P h; P x; int n; P a[16]; char z1; bool on; };
extern "C" void fn_000983e0(S* s) { if (s->on && s->h) { if (s->x) fn_00bc3c70(s->h, s->x); for (int i = 0; i < s->n; i++) if (s->a[i]) fn_00bc3c70(s->h, s->a[i]); fn_00bc3a10(s->h); s->h = 0; s->on = 0; } }
