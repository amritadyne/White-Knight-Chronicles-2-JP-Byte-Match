#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00bc8ba0(void*);
extern "C" void fn_00bc8bd0(void*);
extern "C" void fn_00bc8b90(void*);
extern "C" void fn_00bc90f0(void*);
struct Bs { char p[264]; Bs() __asm__("fn_00bc8bc0"); virtual ~Bs() __asm__("fn_00bc8bb0"); virtual void k(); void fin() { fn_00bc8ba0(this); } };
struct X : Bs { X* self; X() { self = this; } virtual ~X() { fin(); } virtual void k(); };
struct M { char m[4008]; M() { fn_00bc8bd0(this); } ~M() { fn_00bc8b90(this); } };
struct N { char n[4]; };
struct D_008f41d4 { X x; M m; u32 f4280; u32 f4284; N n; char u[44]; int f4336; int f4340; u32 f4344; bool f4348; D_008f41d4(); };
D_008f41d4::D_008f41d4() {
f4280=0;
f4284=0;
f4344=0;
f4340=-1;
fn_00bc90f0(&n);
f4348=0;
f4336=-1;
}
struct D_008f42f8 { X x; M m; u32 f4280; u32 f4284; N n; char u[44]; int f4336; int f4340; u32 f4344; bool f4348; D_008f42f8(); };
D_008f42f8::D_008f42f8() {
f4280=0;
f4284=0;
f4344=0;
f4340=-1;
fn_00bc90f0(&n);
f4348=0;
f4336=-1;
}
