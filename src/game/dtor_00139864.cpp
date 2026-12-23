#include "wkc2_ref.h"

extern "C" void fn_000bf800(void*);
struct Bs_00139864 { virtual ~Bs_00139864() __asm__("fn_000bf80c"); };
struct M_00139864 : Bs_00139864 { virtual ~M_00139864() { fn_000bf800(this); } char p[268]; };
struct N_00139864 { ~N_00139864() __asm__("fn_00032978"); char x[176]; };
struct I_00139864 { ~I_00139864() __asm__("fn_0013ab14"); char x[56]; };
struct E_00139864 { char a[8]; I_00139864 i; };
struct D_00139864 { M_00139864 m; N_00139864 n, o; char z[36072]; E_00139864 e[768]; ~D_00139864(); };
D_00139864::~D_00139864() {}
// as ._ZN10D_00139864D1Ev 00139864
