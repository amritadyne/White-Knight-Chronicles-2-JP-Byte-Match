#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_000bf800(void*);
extern "C" void fn_0050f1cc(void*);
extern "C" void fn_0050bf68(void*);
extern "C" void fn_004e2334(void*);
extern "C" void fn_004e2f60(void*);
extern "C" void fn_004dfde4(void*);
struct Bs { char p[264]; Bs() __asm__("fn_000bf7c0"); virtual ~Bs() __asm__("fn_000bf80c"); virtual void k(); void fin() { fn_000bf800(this); } };
struct X : Bs { void* self; X(void* o) { self = o; } virtual ~X() { fin(); } virtual void k(); };
struct M1 { char p[992]; M1() { fn_0050f1cc(this); } ~M1() { fn_0050bf68(this); } };
struct M2 { char p[164]; M2() { fn_004e2334(this); } ~M2() { fn_004e2f60(this); } };
struct M3 { char p[24]; M3() { fn_004dfde4(this); } };
struct D_0050a2ac { virtual void k(); X x; int z[3]; M1 m1; M2 m2; M3 m3; double f1472; union { struct { u64 x0 : 32, b0 : 1, b1 : 1, b2 : 1, b3 : 1, x1 : 28; }; struct { int i1480; u16 h; s8 f1486; }; }; int f1488; u8 f1492, f1493; D_0050a2ac(); };
D_0050a2ac::D_0050a2ac() : x(this) {
f1472=0;
f1492=0;
f1493=0;
x0=0;
b0=1;
b1=0;
b2=1;
b3=0;
f1488=10;
f1486=-1;
}
struct D_0050a41c { virtual void k(); X x; int z[3]; M1 m1; M2 m2; M3 m3; double f1472; union { struct { u64 x0 : 32, b0 : 1, b1 : 1, b2 : 1, b3 : 1, x1 : 28; }; struct { int i1480; u16 h; s8 f1486; }; }; int f1488; u8 f1492, f1493; D_0050a41c(); };
D_0050a41c::D_0050a41c() : x(this) {
f1472=0;
f1492=0;
f1493=0;
x0=0;
b0=1;
b1=0;
b2=1;
b3=0;
f1488=10;
f1486=-1;
}
