#include "wkc2.h"
struct B { char p[272]; void* c; }; struct A { int z[2]; B* b; }; struct G { char p[108]; A* a; };
extern G* g_014a54b8; extern "C" void* fn_00bc8360(void*, u16, int, int); 
extern "C" void* fn_0082874c(u16 a, int b) { void* r = 0; A* p = g_014a54b8->a; if (p && p->b && p->b->c) { void* c = p->b->c; if (b) r = fn_00bc8360(c, a, 1, 0); else r = fn_00bc8360(c, a, 0, 0); } return r; }
