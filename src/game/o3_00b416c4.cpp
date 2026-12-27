extern "C" void stub_any();
#include "wkc2.h"
struct Cb_00b416c4 { int x[2]; u32* p; void w(u32 a, u32 b) { p[0] = a; p[1] = b; p += 2; } void w3(u32 a, u32 b, u32 d) { p[0] = a; p[1] = b; p[2] = d; p += 3; }  }; struct X_00b416c4 { int x[2]; char* q; Cb_00b416c4* cb() { return (Cb_00b416c4*)(q + 8); } };
union Cl_00b416c4 { struct { float a; }; struct { int z; u8 b[4]; }; };
void f_00b416c4(void* o, char* s, X_00b416c4* x) { Cl_00b416c4* k = (Cl_00b416c4*)(s + 16); x->cb()->w(0x41d8c, k->b[3] | (u32)(k->a * 16777215.0f) << 8); }
// as ._Z10f_00b416c4PvPcP10X_00b416c4 00b416c4
