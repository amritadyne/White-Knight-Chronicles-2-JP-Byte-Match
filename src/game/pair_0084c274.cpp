#include "wkc2.h"
struct P2 { u32 a, b; }; struct S { char p[280]; P2 t[6]; };
extern "C" {
extern "C" u8 fn_0084c274(S* s, int f) { u32 n = 0; for (int i = 0; i < 6; i++) { P2* q = &s->t[i]; if (q->a != q->b) { if (!f || s->t[i].b != 0) n++; } } return n; }
}
