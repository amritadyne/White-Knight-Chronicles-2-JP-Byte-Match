#include "wkc2.h"
struct P { u32 a; u16 h; u8 z[2]; bool d[4]; char z1[48012]; }; struct S { char z0[144358]; bool x, y; u32 z; char z1[12]; P p; char z2[48024]; bool w; }; extern "C" void fn_00bc2f30(void*, int, u32); 
extern "C" void fn_00774244(S* s) { P* p = &s->p; s->w = false; fn_00bc2f30(p, 0, 48024); p->a = 0; p->d[3] = 0; p->d[0] = 0; p->d[1] = 0; p->d[2] = 0; s->x = false; s->y = false; s->z = 0; p->h = 1000; }
