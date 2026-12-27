#include "wkc2.h"
struct P { u32 a; u16 h; u8 z[2]; bool d[4]; char z1[984]; }; struct S { char z[248]; P p; bool y; char z1[896]; bool x, w; }; extern "C" void fn_00bc2f30(void*, int, u32); 
extern "C" void fn_00798168(S* s) { P* p = &s->p; fn_00bc2f30(p, 0, 996); p->a = 0; p->d[3] = 0; p->d[0] = 0; p->d[1] = 0; p->d[2] = 0; s->w = false; s->y = false; s->x = false; p->h = 1000; }
