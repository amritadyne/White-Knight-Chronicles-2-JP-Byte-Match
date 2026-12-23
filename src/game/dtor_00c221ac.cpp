#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" void fn_000368d4(void*, int);
struct E_00c221ac { char p[36]; ~E_00c221ac() { fn_000368d4(this, 1); } };
struct Rt_00c221ac { virtual ~Rt_00c221ac() {} };
struct N_00c221ac : Rt_00c221ac { virtual ~N_00c221ac() {} char q[104]; };
struct Bs_00c221ac { virtual ~Bs_00c221ac() {} char q[12]; };
struct D_00c221ac : Bs_00c221ac { N_00c221ac n; E_00c221ac e; virtual ~D_00c221ac(); };
D_00c221ac::~D_00c221ac() {}
// as ._ZN10D_00c221acD0Ev 00c221ac
// as ._ZN10D_00c221acD10E_00c221acv 00c22248
