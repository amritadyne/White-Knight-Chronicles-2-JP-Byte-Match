#include "wkc2.h"
extern "C" void fn_000bf800(void*);
struct Bs { char p[264]; Bs() __asm__("fn_000bf7c0"); virtual ~Bs() __asm__("fn_000bf80c"); virtual void k(); void fin() { fn_000bf800(this); } };
struct X : Bs { void* self; X(void* o) { self = o; } virtual ~X() { fin(); } virtual void k(); };
extern "C" void fn_000368d4(void*, int);
struct Z { int f0; u32 f4, f8, f12; bool f16, f17, f18; u32 f20; int f24; void clr(int x) { fn_000368d4(this, x); } void c() { f0 = -1; f4 = 0; f8 = 0; f12 = 0; f16 = 0; f17 = 0; f18 = 1; f20 = 0; clr(0); } }; struct E : Z { E() { c(); } ~E() { clr(1); } };
extern "C" void fn_006a8a24(void*); struct M1 { char p[28]; ~M1() { fn_006a8a24(this); }  };
extern "C" void fn_0004694c(void*); struct M2 { char p[28]; ~M2() { fn_0004694c(this); }  };
extern "C" void fn_00032978(void*); struct M3 { char p[28]; ~M3() { fn_00032978(this); }  };
struct D_006d234c { X x; char g272[532]; M3 a; char g832[168]; M2 b; char g1028[13084]; M1 c; char g14140[156]; struct E3 { E d[3]; } d; E e; E f;  E h; char g14464[1508]; E i; char g16000[136]; E j; ~D_006d234c(); };
D_006d234c::~D_006d234c() { }
