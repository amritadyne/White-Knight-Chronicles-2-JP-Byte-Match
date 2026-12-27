#include "wkc2.h"
struct A2 { char p[164]; void* h; char q[116]; void* x; }; struct A1 { char p[8]; A2* c; }; struct G0 { char p[108]; A1* b; };
extern G0* g_014a54b8; struct E { int p[6]; u32 z : 1; bool f : 1; u32 c : 30; }; extern "C" E* fn_0046f528(void*, void*, int); extern "C" void* fn_00039e24(void*); extern "C" void fn_0003b008(void*, int); 
extern "C" void fn_00374304(void* s, int n, void** a) { E* e = fn_0046f528(g_014a54b8->b->c->h, fn_00039e24(*a), 18); if (e && e->f) fn_0003b008(s, 1); else fn_0003b008(s, 0); }
