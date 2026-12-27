#include "wkc2.h"
struct E { union { int w; struct { u32 on : 1, a : 12, f : 1, b : 18; }; }; char p[116]; }; struct B { char p[284]; void* c; }; struct A { char p[8]; B* b; }; struct G { char p[108]; A* a; }; extern G* g_00321bc4_0; extern "C" E* fn_003f49ac(void*);
extern "C" void fn_00321bc4() { E* e = fn_003f49ac(g_00321bc4_0->a->b->c); for (E* z = e + 16; e < z; e++) if (e->on) e->f = 0; }
