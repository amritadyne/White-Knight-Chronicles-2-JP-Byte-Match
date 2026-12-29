#include "wkc2.h"
extern "C" { void fn_000bf800(void*); void fn_000368d4(void*, int); }
struct Bs { char p[264]; Bs() __asm__("fn_000bf7c0"); virtual ~Bs() __asm__("fn_000bf80c"); virtual void k(); void fin() { fn_000bf800(this); } };
struct X : Bs { void* self; X() { self = this; } virtual ~X() { fin(); } virtual void k(); };
struct Z0 { int f0; u32 f4, f8, f12; bool f16, f17, f18; u32 f20; Z0() : f0(-1), f4(0), f8(0), f12(0), f16(0), f17(0), f18(1), f20(0) {} };
struct Z : Z0 { int f24; void clr(int x) { fn_000368d4(this, x); } }; struct E : Z { E() { clr(0); } ~E() { clr(1); } }; //EA
struct M1 { char p[196]; M1() __asm__("fn_00069a7c"); ~M1() __asm__("fn_00032978"); };
struct M2 { char p[4008]; M2() __asm__("fn_00047d7c"); ~M2() __asm__("fn_0004694c"); };
struct M3 { char p[184]; M3() __asm__("fn_006a90cc"); ~M3() __asm__("fn_006a8a24"); };
struct M4 { char p[552]; M4() __asm__("fn_0008a2f8");  };
struct H8 { char p[156]; u16 k156; char q[90]; H8() : k156(0) {} };
struct D_006d18c8 { X x; char q0[532]; M1 m1; M2 m2; u32 k5008; char q1[468]; H8 h[30]; char q2[1192]; M3 m3; E a[3]; E b, c, d; char q3[956]; M4 m4; E e; char q4[136]; E f; D_006d18c8(); };
D_006d18c8::D_006d18c8() { k5008 = 0; }
