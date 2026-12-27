#include "wkc2.h"
struct A2 { char p[164]; void* h; char q[116]; void* x; }; struct A1 { char p[8]; A2* c; }; struct G0 { char p[108]; A1* b; };
extern G0* g_014a54b8; struct E { bool a : 1; u32 z : 9; bool b : 1; u32 c : 21; char p[116]; }; extern "C" E* fn_003f49ac(void*); 
extern "C" int fn_00108228() { E* e = fn_003f49ac(g_014a54b8->b->c->x); for (u16 i = 0; i < 16; i++, e++) { if (e->a && !e->b) return 0; } return 1; }
