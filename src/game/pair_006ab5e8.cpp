#include "wkc2.h"
extern "C" struct Q { u32 a, b, c, d; }; struct O { char p[1060]; Q q; }; struct S { char p[604]; O* o; }; extern "C" { void fn_006ab5e8(S* s, Q* q) { O* o = s->o; u32 d = q->d, a = q->a, b = q->b, c = q->c; o->q.a = a; o->q.d = d; o->q.c = c; o->q.b = b; } }
