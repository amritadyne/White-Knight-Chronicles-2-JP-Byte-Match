#include "wkc2_ref.h"

extern "C" void fn_000bf800(void*);
extern "C" void fn_000368d4(void*, int);
struct Bs_0080e8b0 { virtual ~Bs_0080e8b0() __asm__("fn_000bf80c"); };
struct M_0080e8b0 : Bs_0080e8b0 { virtual ~M_0080e8b0() { fn_000bf800(this); } char p[268]; };
struct N_0080e8b0 { ~N_0080e8b0() __asm__("fn_0004694c"); char x[4008]; };
struct E_0080e8b0 { ~E_0080e8b0() { fn_000368d4(this, 1); } char x[28]; };
struct D_0080e8b0 { M_0080e8b0 m; N_0080e8b0 n; E_0080e8b0 e[3]; ~D_0080e8b0(); };
D_0080e8b0::~D_0080e8b0() {}
// as ._ZN10D_0080e8b0D1Ev 0080e8b0
