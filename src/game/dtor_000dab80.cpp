#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" void fn_00bc3740(void*);
struct Ptr_000dab80 { void* p; ~Ptr_000dab80() { if (p) { fn_00bc3740(p); p = 0; } } };
struct M8_000dab80 { char p[32]; ~M8_000dab80() __asm__("fn_000d90b8"); };
struct Bs_000dab80 { virtual ~Bs_000dab80() __asm__("fn_000c3960"); char q[4]; };
struct D_000dab80 : Bs_000dab80 { M8_000dab80 m; Ptr_000dab80 a, b; virtual ~D_000dab80(); };
D_000dab80::~D_000dab80() {}
// as ._ZN10D_000dab80D0Ev 000dab80
// as ._ZN10D_000dab80D1Ev 000daa7c
// as ._ZN10D_000dab80D2Ev 000dac94
