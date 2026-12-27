#include "wkc2.h"
struct A2 { char p[164]; void* h; char q[116]; void* x; }; struct A1 { A1() {} char p[8]; A2* c; }; struct G0 { G0() {} char p[108]; A1* b; };
extern G0* g_014a54b8; struct E { E() {} u16 z : 8; bool f : 1; u32 c : 23; u8 p[116]; bool on() { return f; } }; struct E16; inline E* at(E* e, bool i) { return (i + e); } extern "C" E* fn_003f49ac(void*); extern "C" void fn_0003fab4(void*, int); 
extern "C" int fn_00340a38(void* s) { int r; r = 1; __typeof__(g_014a54b8->b->c->x) x_1 = g_014a54b8->b->c->x; __typeof__(x_1) x_0 = g_014a54b8->b->c->x; E* e = fn_003f49ac(x_0); for (int i = 0; 16 > i; ++i) if (!((E*)e)[i].on()) { r = 0; break; } fn_0003fab4(s, r); return 1;}
