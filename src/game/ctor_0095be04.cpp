#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00bc8ba0(void*);
extern "C" void fn_00bcc700(void*);
struct Bs { char p[264]; Bs() __asm__("fn_00bc8bc0"); virtual ~Bs() __asm__("fn_00bc8bb0"); virtual void k(); void fin() { fn_00bc8ba0(this); } };
struct X : Bs { X* self; X() { self = this; } virtual ~X() { fin(); } virtual void k(); };
struct N { int a[4]; N() { fn_00bcc700(this); } };struct M { char p[20]; N n; };
struct D_0095be04 { X x; char q[532]; M m[48]; D_0095be04(); };
D_0095be04::D_0095be04() { }
struct D_0095beec { X x; char q[532]; M m[48]; D_0095beec(); };
D_0095beec::D_0095beec() { }
