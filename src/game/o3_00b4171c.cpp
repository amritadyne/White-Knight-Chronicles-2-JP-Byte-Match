extern "C" void stub_any();
#include "wkc2.h"
struct Cb_00b4171c { int x[2]; u32* p; void w(u32 a, u32 b) { p[0] = a; p[1] = b; p += 2; } void w3(u32 a, u32 b, u32 d) { p[0] = a; p[1] = b; p[2] = d; p += 3; }  }; struct X_00b4171c { int x[2]; char* q; Cb_00b4171c* cb() { return (Cb_00b4171c*)(q + 8); } };
union Cl_00b4171c { struct { float r, g, b, a; }; float f[4]; };
void f_00b4171c(void* o, char* s, X_00b4171c* x) { Cl_00b4171c* k = (Cl_00b4171c*)(s + 16); x->cb()->w(0x41d90, (u8)(k->a * 255.0f) << 24 | (u8)(k->r * 255.0f) << 16 | (u8)(k->g * 255.0f) << 8 | (u8)(k->b * 255.0f)); }
// as ._Z10f_00b4171cPvPcP10X_00b4171c 00b4171c
