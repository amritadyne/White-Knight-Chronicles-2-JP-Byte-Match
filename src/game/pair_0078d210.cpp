#include "wkc2.h"
extern "C" void* fn_00bc2f30(void*, int, u32); struct P { u32 a; u16 h; u8 z[2]; bool d[4]; char z1[14656]; }; struct S { char z[1416]; P p; char z1[44821]; bool y; char z2[3774]; bool x; }; extern "C" void fn_0078d210(S* s) { P* p = &s->p; fn_00bc2f30(p, 0, 14668); p->a = 0; p->d[3] = 0; p->d[0] = 0; p->d[1] = 0; p->d[2] = 0; s->y = false; s->x = false; p->h = 1000; }
