#include "wkc2_ref.h"

extern "C" void fn_000bf800(void*);
struct Bs_0081bb8c { virtual ~Bs_0081bb8c() __asm__("fn_000bf80c"); };
struct M_0081bb8c : Bs_0081bb8c { virtual ~M_0081bb8c() { fn_000bf800(this); } char p[272]; };
struct N_0081bb8c { ~N_0081bb8c() __asm__("fn_0004694c"); int x; };
struct D_0081bb8c { int a; M_0081bb8c m; N_0081bb8c n; ~D_0081bb8c(); };
D_0081bb8c::~D_0081bb8c() {}
// as ._ZN10D_0081bb8cD1Ev 0081bb8c
