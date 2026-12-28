#include "wkc2.h"
struct P { char p[4414]; u8 b; }; struct Q1 { char p[4380]; u32 f; }; struct S { u32 z; P* p; Q1* q; u32 f; }; extern "C" { void fn_00803fc4(P*, void*); void fn_0080dc94(Q1*, void*); short fn_008027d4(P*); void fn_0080dc0c(Q1*); bool fn_0080278c(P*); }
extern "C" {
extern "C" int fn_008049a0(S* s, void* a) { if (s->p) fn_00803fc4(s->p, a); if (s->q) { if (s->f & 4) { if (!fn_0080278c(s->p)) { s->f &= ~6; s->q->f &= ~4; } } else if (s->f & 2) { s->f |= 4; s->q->f |= 4; } if (s->p->b && fn_008027d4(s->p)) fn_0080dc0c(s->q); fn_0080dc94(s->q, a); } return 1; }
}
