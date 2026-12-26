#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_000bf800(void*);
extern "C" void fn_00047d7c(void*);
struct Bs { char p[264]; Bs() __asm__("fn_000bf7c0"); virtual ~Bs() __asm__("fn_000bf80c"); virtual void k(); void fin() { fn_000bf800(this); } };
struct X : Bs { void* self; X() { self = this; } virtual ~X() { fin(); } virtual void k(); };
struct M { int a; M() { fn_00047d7c(this); } };
struct D_0069f154 { X x; M m; char q[4044]; int f4320, f4324; char r[8]; u32 f4336, f4340, f4344, f4348, f4352; char s[28]; int f4384, f4388; bool b[5]; char u[7]; u32 f4404, f4408; D_0069f154(); };
D_0069f154::D_0069f154() {
f4384=-1;
f4320=0;
b[0]=0;
f4324=0;
f4336=0;
f4340=0;
f4344=0;
f4348=0;
f4352=0;
b[1]=0;
b[2]=0;
b[3]=0;
b[4]=0;
f4404=0;
f4388=-1;
f4408=0;
}
struct D_0069f300 { X x; M m; char q[4044]; int f4320, f4324; char r[8]; u32 f4336, f4340, f4344, f4348, f4352; char s[28]; int f4384, f4388; bool b[5]; char u[7]; u32 f4404, f4408; D_0069f300(); };
D_0069f300::D_0069f300() {
f4384=-1;
f4320=0;
b[0]=0;
f4324=0;
f4336=0;
f4340=0;
f4344=0;
f4348=0;
f4352=0;
b[1]=0;
b[2]=0;
b[3]=0;
b[4]=0;
f4404=0;
f4388=-1;
f4408=0;
}
