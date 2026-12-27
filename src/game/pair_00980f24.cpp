#include "wkc2.h"
#include "wkc2.h"
struct D { char z[18]; s16 k; }; struct N { N* pv; N* nx; D* d; }; struct S { S() {} char p0[3076]; N* hd; D* t[256]; };
extern "C" int fn_00bc80a0(void*, int, u32);
extern "C" void fn_00980f24(S* s) { D** p = s->t; fn_00bc80a0(p, 0, 1024); for (N* n = s->hd; n; n = n->nx) { D* d = n->d; if (d && d->k == 2) *p++ = d; } for (N* n = s->hd; n; n = n->nx) { D* d = n->d; if (d && d->k != 2) *p++ = d; }}
