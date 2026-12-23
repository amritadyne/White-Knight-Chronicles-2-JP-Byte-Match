#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" void fn_010591e8(void*);
extern "C" void fn_010593e8(void*);
extern "C" void fn_010593a8(void*);
struct Rt_00bd4750 { virtual ~Rt_00bd4750() {} };
struct Em_00bd4750 : Rt_00bd4750 {};
struct Bs_00bd4750 : Em_00bd4750 { virtual ~Bs_00bd4750() {} char q[10620]; };
struct D_00bd4750 : Bs_00bd4750 { char m[1348]; void* mo; void* t; int z[3]; u8 on; virtual ~D_00bd4750(); };
D_00bd4750::~D_00bd4750() { on = 0; if (mo) fn_010591e8(m); if (t) { fn_010593e8(t); fn_010593a8(t); t = 0; } }
// as ._ZN10D_00bd4750D0Ev 00bd4750
// as ._ZN10D_00bd4750D1Ev 00bd4818
