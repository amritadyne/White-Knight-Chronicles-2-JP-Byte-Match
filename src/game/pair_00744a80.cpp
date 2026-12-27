#include "wkc2.h"
struct Q { u16 a, b, z, c; char p[50]; u16 d, z2, e; }; struct S { char p[44]; Q q; char r[378]; u16 h; char t[46292]; u16 x, y; };
extern "C" void fn_00744a80(S* s) { S* t = (S*)(u32)s; Q* q = &s->q; int m = 10; if (s->h <= 9) m = s->h; q->d = m; q->e = s->h; q->b = t->x; q->c = t->y; }
