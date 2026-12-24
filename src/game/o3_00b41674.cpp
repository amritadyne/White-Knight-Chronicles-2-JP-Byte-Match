extern "C" void stub_any();
#include "wkc2.h"
struct Cb_00b41674 { int x[2]; u32* p; void w(u32 a, u32 b) { p[0] = a; p[1] = b; p += 2; } void w3(u32 a, u32 b, u32 d) { p[0] = a; p[1] = b; p[2] = d; p += 3; }  }; struct X_00b41674 { int x[2]; char* q; Cb_00b41674* cb() { return (Cb_00b41674*)(q + 8); } };
struct C_00b41674 { int x[4]; int v; };
void f_00b41674(void* o, C_00b41674* c, X_00b41674* x) { Cb_00b41674* b = x->cb(); b->w(0x41d94, c->v); b->w(0x40100, 0); }
// as ._Z10f_00b41674PvP10C_00b41674P10X_00b41674 00b41674
