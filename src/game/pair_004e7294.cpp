#include "wkc2.h"
struct V { char p[20]; u8 b; }; struct C { char p[1444]; V v; }; struct G { int z[11]; C* c; }; struct B { int a; u32 z : 9; bool f : 1; u32 y : 22; }; struct D { int z[2]; B* b; };
extern G* g_014fae3c; extern "C" D g_014fd470; extern "C" int fn_0003f9e4(void*); extern "C" void fn_004dfe04(void*); extern "C" void fn_004dfe38(void*, int); 
extern "C" int fn_004e7294(void* s) { int k = fn_0003f9e4(s); C* c = g_014fae3c->c; if (c) { V* v = &c->v; if (k == 0) { if (g_014fd470.b->f) v->b = k; fn_004dfe04(v); } else { if (g_014fd470.b->f) fn_004dfe38(v, 0); else v->b = 1; } return 1; } return 0; }
