#include "wkc2.h"
extern "C" { void fn_00bc8090(void*); float fn_00a77c4c(float); } struct Q { char p[480]; u8 k; }; struct S { char p[48]; char c[58]; u16 a, b, d; char q[8]; u8 f; char r[3]; u8 g; char t[79]; Q* q2; };
extern "C" {
extern "C" void fn_0083b320(S* s) { fn_00bc8090(s->c); s->f = 1; s->g = 0; if (s->q2) { s->a = (int)fn_00a77c4c(s->q2->k * 0.125f + 0.99f) + 1; s->d = s->a; s->g = s->a - 1; } }
}
