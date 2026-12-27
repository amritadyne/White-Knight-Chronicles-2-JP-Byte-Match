#include "wkc2.h"
#include "wkc2.h"
struct E { u8 a, b; char z[22]; }; struct P { E e[9]; char z[16]; }; struct C { int z[2]; void* p; }; extern C* g_014fae3c;
struct O { u16 a : 4; u16 b : 4; u16 c : 8; }; extern "C" void fn_002aeec8(void*, P**, int*);
extern "C" void fn_0054c4e8(O* o, u16 a, u16 b) { P* p; int q; fn_002aeec8(g_014fae3c->p, &p, &q); E* e = &p[a].e[b]; o->a = e->a; o->b = e->b; }
