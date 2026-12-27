#include "wkc2.h"
struct L { void *a, *b, *c, *d, *e, *f; int n; }; struct S { char p0[36]; void* p; char p1[1440]; int a, b, c; int y[2]; int d, e, f; char q[876]; union { int k; struct { u16 y0, h; }; }; }; extern "C" void fn_005fd340(void*, void*, void*, u16, int); 
extern "C" void fn_00609170(S* s, int a, u8 b) { L l = { &s->a, &s->b, &s->e, &s->f, &s->c, &s->d, 730 }; if (a) s->k = b; void* p = s->p; fn_005fd340(p, (char*)p + 8, &l, s->h, 0); }
