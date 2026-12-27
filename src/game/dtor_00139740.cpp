#include "wkc2_ref.h"

extern "C" void fn_000bf800(void*);
struct Bs_00139740 { virtual ~Bs_00139740() __asm__("fn_000bf80c"); };
struct M_00139740 : Bs_00139740 { virtual ~M_00139740() { fn_000bf800(this); } char p[268]; };
struct N_00139740 { ~N_00139740() __asm__("fn_00032978"); char x[176]; };
struct I_00139740 { ~I_00139740() __asm__("fn_0013ab14"); char x[56]; };
struct E_00139740 { char a[8]; I_00139740 i; };
struct D_00139740 { M_00139740 m; N_00139740 n, o; char z[36072]; E_00139740 e[768]; ~D_00139740(); };
D_00139740::~D_00139740() {}
// as ._ZN10D_00139740D1Ev 00139740
