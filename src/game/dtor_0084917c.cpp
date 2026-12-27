#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00bc8ba0(void*);
extern "C" void fn_00bc8b90(void*);
extern "C" void fn_00bc90e0(void*, int);
struct Bs { char p[264]; Bs() __asm__("fn_00bc8bc0"); virtual ~Bs() __asm__("fn_00bc8bb0"); virtual void k(); void fin() { fn_00bc8ba0(this); } };
struct X : Bs { X* self; X() { self = this; } virtual ~X() { fin(); } virtual void k(); };

struct E { char p[28]; ~E() { fn_00bc90e0(this, 1); } };
struct M { char p[8]; ~M() { fn_00bc8b90(this); } };
struct D_0084917c { X x; E e[1]; char q[4]; M m; ~D_0084917c(); };
D_0084917c::~D_0084917c() { }
struct D_008495b0 { X x; E e[1]; char q[4]; M m; ~D_008495b0(); };
D_008495b0::~D_008495b0() { }
