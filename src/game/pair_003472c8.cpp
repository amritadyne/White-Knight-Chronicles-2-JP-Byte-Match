#include "wkc2.h"
struct A2 { char p[164]; void* h; char q[116]; void* x; }; struct A1 { char p[8]; A2* c; }; struct G0 { char p[108]; A1* b; };
extern G0* g_014a54b8; struct E { bool a : 1; bool c : 1; u32 z : 8; bool b : 1; u32 d : 21; char p[116]; }; extern "C" E* fn_003f49ac(void*); extern "C" u8 fn_0054bb74(); extern "C" void fn_0003fab4(void*, int); 
extern "C" int fn_003472c8(void* s) { if (!fn_0054bb74()) { fn_0003fab4(s, 1); return 1; } E* e = fn_003f49ac(g_014a54b8->b->c->x); int r = 1; for (u16 i = 0; i < 16; i++, e++) if (e->a) { if (!e->b || e->c) { r = 0; break; } } fn_0003fab4((void*)s, r); return 1; }
