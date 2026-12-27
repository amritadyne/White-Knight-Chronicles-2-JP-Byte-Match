#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00bc8ba0(void*);
extern "C" void fn_00bc8bd0(void*);
struct Bs { char p[264]; Bs() __asm__("fn_00bc8bc0"); virtual ~Bs() __asm__("fn_00bc8bb0"); virtual void k(); void fin() { fn_00bc8ba0(this); } };
struct X : Bs { X* self; X() { self = this; } virtual ~X() { fin(); } virtual void k(); };
struct M { int a; M() { fn_00bc8bd0(this); } };
struct D_00929878 { X x; M m; char q[4004]; u32 f4280, f4284, f4288; char r[1756]; u64 b0 : 1, b1 : 63; D_00929878(); };
D_00929878::D_00929878() {
b0 = 0;
f4280 = 0;
f4284 = 0;
f4288 = 0;
}
struct D_00929a98 { X x; M m; char q[4004]; u32 f4280, f4284, f4288; char r[1756]; u64 b0 : 1, b1 : 63; D_00929a98(); };
D_00929a98::D_00929a98() {
b0 = 0;
f4280 = 0;
f4284 = 0;
f4288 = 0;
}
