extern "C" void stub_any();
#include "wkc2.h"
struct Cb { int x[2]; u32* p; void w(u32 a, u32 b) { p[0] = a; p[1] = b; p += 2; } void w3(u32 a, u32 b, u32 d) { p[0] = a; p[1] = b; p[2] = d; p += 3; }  }; struct X { int x[2]; char* q; Cb* cb() { return (Cb*)(q + 8); } };
struct C { int x[4]; int v; };
void f(void* o, C* c, X* x) { Cb* b = x->cb(); b->w(0x41d94, c->v); b->w(0x40100, 0); }
// as ._Z1fPvP1CP1X 00b41674
