#include "wkc2.h"
struct N { void* a; u32 b; void* c; u32 d, e, f; N* n; }; struct S { int x; u32 b; int y; u32 lo, hi; char z[36]; N* l; u32 k; u32 al(u32 n) { if (hi - lo < n) return 0; hi -= n; return b + hi; } };
void f(S* s, void* a, u32 b, u32 c, void* d, u32 e, u32 f) { N* p = (N*)s->al(sizeof(N)); p->a = a; p->b = b; p->d = c; p->f = f; p->c = d; s->k += b; p->e = e; s->l->n = p; s->l = p; p->n = 0; }
// as ._Z1fP1SjjjjjjX 00b332a4
