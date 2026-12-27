#include "wkc2.h"
#include "wkc2.h"
struct Mm { char z[404]; void* h; }; struct S { char p0[1000]; Mm m; };
struct O { char p0[576]; u8 a, b, c, d, e; };
enum En { e0, e1, e2, e5 = 5 }; extern "C" { void fn_0004cf10(Mm*, void*, u32, En, int); void fn_0004dfc8(Mm*, void*, u32, int, u8); }
extern "C" void fn_006c9fcc(S* s, O* o, u32 a, u32 b) { Mm* m = &s->m; void* h = m->h; En n = e0; if (o->c == 1) { if (o->a) { if (o->d) n = e2; else n = e1; } } else if (o->a) { if (o->e) n = e5; else n = e1; } fn_0004cf10(m, h, a, n, 1); fn_0004dfc8(m, h, b, 1, o->b); }
