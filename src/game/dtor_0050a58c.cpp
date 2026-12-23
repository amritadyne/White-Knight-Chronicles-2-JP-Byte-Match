#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
struct A1_0050a58c { char p[4]; ~A1_0050a58c() __asm__("fn_004dfdfc"); };
struct A2_0050a58c { char p[164]; ~A2_0050a58c() __asm__("fn_004e2f60"); };
struct A3_0050a58c { char p[992]; ~A3_0050a58c() __asm__("fn_0050bf68"); };
extern "C" void fn_000bf800(void*);
struct Q_0050a58c { ~Q_0050a58c() __asm__("fn_000bf80c"); };
struct N_0050a58c : Q_0050a58c { virtual ~N_0050a58c() { fn_000bf800(this); } char q[280]; };
struct D_0050a58c { virtual ~D_0050a58c(); N_0050a58c n; A3_0050a58c c; A2_0050a58c b; A1_0050a58c a; };
D_0050a58c::~D_0050a58c() {}
// as ._ZN10D_0050a58cD0Ev 0050a58c
// as ._ZN10D_0050a58cD1Ev 0050a6a0
// as ._ZN10D_0050a58cD2Ev 0050a7a0
