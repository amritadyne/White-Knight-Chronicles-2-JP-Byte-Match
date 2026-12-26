#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00bc8ba0(void*);
extern "C" void fn_00bc8bd0(void*);
extern "C" void fn_00bc8b90(void*);
extern "C" void fn_00bc90e0(void*, int);
extern "C" void fn_00bc8b80(void*, const char*, int);
struct Bs { char p[264]; Bs() __asm__("fn_00bc8bc0"); virtual ~Bs() __asm__("fn_00bc8bb0"); virtual void k(); void fin() { fn_00bc8ba0(this); } };
struct X : Bs { X* self; X() { self = this; } virtual ~X() { fin(); } virtual void k(); };
struct E { int f0; u32 f4, f8, f12; bool f16, f17, f18; u32 f20; int f24; E() {
f0=-1;
f18=1;
f4=0;
f8=0;
f12=0;
f16=0;
f17=0;
f20=0;
fn_00bc90e0(this, 0); } ~E() { fn_00bc90e0(this, 1); } };
struct M { char c[5316]; M() { fn_00bc8bd0(this); } ~M() { fn_00bc8b90(this); } };
struct T8 { u32 m[8]; void clear() { m[0] = 0; m[1] = 0; m[2] = 0; m[3] = 0; m[4] = 0; m[5] = 0; m[6] = 0; m[7] = 0; } };
struct D_00849280 { X x; E e[1]; int z; M m; T8 t; D_00849280(); };
D_00849280::D_00849280() { t.clear(); fn_00bc8b80(this, "ShopMenu", 25); }
struct D_00849418 { X x; E e[1]; int z; M m; T8 t; D_00849418(); };
D_00849418::D_00849418() { t.clear(); fn_00bc8b80(this, "ShopMenu", 25); }
