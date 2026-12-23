#include "wkc2_ref.h"

extern "C" void fn_000bf800(void*);
struct Bs_0081bd38 { virtual ~Bs_0081bd38() __asm__("fn_000bf80c"); };
struct M_0081bd38 : Bs_0081bd38 { virtual ~M_0081bd38() { fn_000bf800(this); } char p[272]; };
struct N_0081bd38 { ~N_0081bd38() __asm__("fn_0004694c"); int x; };
struct D_0081bd38 { int a; M_0081bd38 m; N_0081bd38 n; ~D_0081bd38(); };
D_0081bd38::~D_0081bd38() {}
// as ._ZN10D_0081bd38D1Ev 0081bd38
