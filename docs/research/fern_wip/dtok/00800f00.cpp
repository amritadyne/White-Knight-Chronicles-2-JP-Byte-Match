#include "wkc2_ref.h"

struct Rt { virtual ~Rt() {} };
extern "C" void fn_00046278(void*);
struct Z { int z0, z1, z2, z3, z4, z5, z6, z7, z8, z9, z10, z11, z12, z13, z14, z15; Z() : z0(0), z1(0), z2(0), z3(0), z4(0), z5(0), z6(0), z7(0), z8(0), z9(0), z10(0), z11(0), z12(0), z13(0), z14(0), z15(0) {} };
struct D : Rt { char p[32]; int a; int b[19]; Z z; int c, d, e0, e, e1, e2, e3; union { struct { u32 f : 2, g : 2, h : 12; }; u16 k[2]; }; D(); virtual ~D(); };
D::D() { a = 0; fn_00046278(b); f = 0; d = 0; e = 0; c = 0; k[1] = 0; g = 0; }
// as ._ZN1DC1Ev 00800f00
