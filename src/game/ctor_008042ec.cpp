#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_000bf800(void*);
extern "C" void fn_00047d7c(void*);
struct Bs { char p[264]; Bs() __asm__("fn_000bf7c0"); virtual ~Bs() __asm__("fn_000bf80c"); virtual void k(); void fin() { fn_000bf800(this); } };
struct X : Bs { X* self; X() { self = this; } virtual ~X() { fin(); } virtual void k(); };
struct M_008042ec { int a; M_008042ec() { fn_00047d7c(this); } };
struct D_008042ec { X x; int z; u16 f276; M_008042ec m; char q[4044]; u32 f4328, f4332, f4336, f4340, f4344; char r[59]; bool f4407, f4408; D_008042ec(); };
D_008042ec::D_008042ec() {
f4328=0;
f4332=0;
f4336=0;
f4340=0;
f4344=0;
f276=0;
f4407=0;
f4408=0;
}
struct M_008043d8 { int a; M_008043d8() { fn_00047d7c(this); } };
struct D_008043d8 { X x; int z; u16 f276; M_008043d8 m; char q[4044]; u32 f4328, f4332, f4336, f4340, f4344; char r[59]; bool f4407, f4408; D_008043d8(); };
D_008043d8::D_008043d8() {
f4328=0;
f4332=0;
f4336=0;
f4340=0;
f4344=0;
f276=0;
f4407=0;
f4408=0;
}
