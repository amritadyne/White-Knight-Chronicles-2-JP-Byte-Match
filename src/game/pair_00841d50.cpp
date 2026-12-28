#include "wkc2.h"
inline bool Bx(u8 v) { return v; }
struct T { char p[1008]; u64 a : 8; u64 f : 1; u64 b : 55; }; struct Q { T* t; }; struct S { char p[4512]; Q* q; char z[4]; u64 c : 13; u64 on : 1; u64 d : 50; char y[5]; u8 k; };
extern "C" { int fn_00841d50(S* s, u8 k) { if (!s->q || !s->q->t || !Bx(s->q->t->f)) return 0; s->on = 1; s->k = k; return 1; } }