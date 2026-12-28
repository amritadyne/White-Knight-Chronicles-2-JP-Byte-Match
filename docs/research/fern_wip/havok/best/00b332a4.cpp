#include "wkc2.h"
struct N { u32 a, b, c, d, e, f; N* n; }; struct S { u8 x; int b; u8 y; u32 lo, hi; char z[36]; N* l; s8 k; inline void* al(s8 n) { if (hi - lo < n) return 0; hi -= n; return (char*)hi + b; } };
void f(S* s, u32 a, u32 b, u32 d, u32 c, u32 e, u32 f) { N* p = (N*)s->al(sizeof(N)); u8 q66 = p->b; q66 = b; p->f = f; s->l->n = p; s->l = p; s->k = s->k + b; p->n = 0; p->a = a; p->c = c; p->e = e; p->d = d; }
// as ._Z1fP1Sjjjjjj 00b332a4
