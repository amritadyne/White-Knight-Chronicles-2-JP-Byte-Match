#include "wkc2.h"
struct L { char a[30736]; }; struct Q { int a; u32 b; }; struct S { char p[54740]; Q q; }; extern "C" int fn_00bce7a8(void*, void*, int, u32);
extern "C" void fn_00012bf4(S* s) { L l; Q* q = &s->q; fn_00bce7a8(q, &l, 0, q->b); }
