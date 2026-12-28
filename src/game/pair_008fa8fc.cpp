#include "wkc2.h"
#include "wkc2.h"
struct Mm { char z[404]; void* h; }; struct S { char p0[344]; Mm m; char p1[10068]; s16 a, b; };
extern s16 g_011af914; extern const float g_011af918; extern "C" void fn_00bc9920(Mm*, void*, u32, s16, s16, float, int, int);
extern "C" void fn_008fa8fc(S* s, int k) { Mm* m = &s->m; void* h = m->h; if (k) fn_00bc9920(m, h, 386, s->b, s->b + g_011af914, g_011af918, 1, 4); else fn_00bc9920(m, h, 385, s->a, s->a - g_011af914, g_011af918, 1, 4); }
