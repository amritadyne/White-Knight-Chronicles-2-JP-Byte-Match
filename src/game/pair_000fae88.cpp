#include "wkc2.h"
#include "wkc2.h"
struct T { int a[15]; }; struct S { char p0[859036]; int a[16]; };
extern "C" void fn_000fae88(S* s, int v) { for (int i = 0; i < 16; i++) if (!s->a[i]) { s->a[i] = v; return; } __builtin_memcpy(&s->a[0], &s->a[1], 60); s->a[15] = v; }
