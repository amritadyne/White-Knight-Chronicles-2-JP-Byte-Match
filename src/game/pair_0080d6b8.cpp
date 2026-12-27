#include "wkc2.h"
#include "wkc2.h"
struct Mm { char z[404]; void* h; }; struct S { char p0[272]; Mm m; };
extern "C" void fn_0004dfc8(Mm*, void*, u32, int, int);
extern "C" void fn_0080d6b8(S* s) { Mm* m = &s->m; void* h = m->h; u32 a[4]; a[0] = 66; a[1] = 5; a[2] = 67; a[3] = 0; for (u32* p = a; *p; p++) fn_0004dfc8(m, h, *p, 1, 0); }
