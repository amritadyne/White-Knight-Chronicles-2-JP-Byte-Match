#include "wkc2.h"
struct E { u32 a; u32 b; }; struct S { char p[3344]; E e[4]; char z[4]; u32 i; }; struct Q { char p[116]; u16 st; }; struct R { char p[508]; Q* q; }; struct G { R* r; }; extern "C" { extern G* g_0052764c_0; void fn_00334ab0(Q*, u32, int, int, int); }
extern "C" {
extern "C" int fn_0052764c(S* s) {  E* e = &s->e[s->i]; if (!e->a) return 0; Q* q = g_0052764c_0->r->q; if (({ bool c_ = q->st != 2; c_; })) { fn_00334ab0(q, e->b, 0, 1, 0); e->a = 0; e->b = 0; s->i++; if (s->i > 3) s->i = 0; return 1; } return 0;  }
}
