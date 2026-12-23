#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
struct M_00220c10 { char p[36]; ~M_00220c10() __asm__("fn_000330c8"); };
extern "C" void fn_000bf800(void*);
struct Q_00220c10 { ~Q_00220c10() __asm__("fn_000bf80c"); };
struct N_00220c10 : Q_00220c10 { virtual ~N_00220c10() { fn_000bf800(this); } char q[124552]; };
struct D_00220c10 { virtual ~D_00220c10(); int x; N_00220c10 n; M_00220c10 m; };
D_00220c10::~D_00220c10() {}
// as ._ZN10D_00220c10D0Ev 00220c10
// as ._ZN10D_00220c10D1Ev 00220cd0
// as ._ZN10D_00220c10D2Ev 00220d84
