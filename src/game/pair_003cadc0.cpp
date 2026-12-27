#include "wkc2.h"
struct E { u8 b, c; }; struct Q { char p[9156]; E a[19]; }; struct S { int z; Q* q; };
extern "C" void fn_003cadc0(S* s) { __builtin_memset(s->q->a, 0, 36); for (int i = 0; i < 19; ) { int k = i; s->q->a[k].b = ++i; } }
