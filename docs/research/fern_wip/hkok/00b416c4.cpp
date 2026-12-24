extern "C" void stub_any();
#include "wkc2.h"
struct Cb { int x[2]; u32* p; void w(u32 a, u32 b) { p[0] = a; p[1] = b; p += 2; } void w3(u32 a, u32 b, u32 d) { p[0] = a; p[1] = b; p[2] = d; p += 3; }  }; struct X { int x[2]; char* q; Cb* cb() { return (Cb*)(q + 8); } };
union Cl { struct { float a; }; struct { int z; u8 b[4]; }; };
void f(void* o, char* s, X* x) { Cl* k = (Cl*)(s + 16); x->cb()->w(0x41d8c, k->b[3] | (u32)(k->a * 16777215.0f) << 8); }
// as ._Z1fPvPcP1X 00b416c4
