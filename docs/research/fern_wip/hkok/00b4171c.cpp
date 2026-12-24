extern "C" void stub_any();
#include "wkc2.h"
struct Cb { int x[2]; u32* p; void w(u32 a, u32 b) { p[0] = a; p[1] = b; p += 2; } void w3(u32 a, u32 b, u32 d) { p[0] = a; p[1] = b; p[2] = d; p += 3; }  }; struct X { int x[2]; char* q; Cb* cb() { return (Cb*)(q + 8); } };
union Cl { struct { float r, g, b, a; }; float f[4]; };
void f(void* o, char* s, X* x) { Cl* k = (Cl*)(s + 16); x->cb()->w(0x41d90, (u8)(k->a * 255.0f) << 24 | (u8)(k->r * 255.0f) << 16 | (u8)(k->g * 255.0f) << 8 | (u8)(k->b * 255.0f)); }
// as ._Z1fPvPcP1X 00b4171c
