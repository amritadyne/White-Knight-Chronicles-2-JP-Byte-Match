#include "wkc2.h"
#include "wkc2.h"
typedef void* P;
extern "C" { void fn_00bc3c70(P, P); void fn_00bc3a10(P); void fn_00bc3c80(P); void fn_00bc3c90(P, P); int fn_00bc3a20(P); void fn_00bc3a40(P); P fn_00096b70(); }
struct S { char z[28]; P h; P x; int n; P a[16]; u8 z1; bool on; };
extern "C" void fn_00098570(S* s, P h) { if (s->on) return; s->h = h; fn_00bc3c80(h); s->on = 1; if (s->x) fn_00bc3c90(s->h, s->x); for (int i = 0; s->n > i; i++) if (s->a[i]) fn_00bc3c90(s->h, s->a[i]); }
