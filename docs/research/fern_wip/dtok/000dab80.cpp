#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" void fn_00bc3740(void*);
struct Ptr { void* p; ~Ptr() { if (p) { fn_00bc3740(p); p = 0; } } };
struct M8 { char p[32]; ~M8() __asm__("fn_000d90b8"); };
struct Bs { virtual ~Bs() __asm__("fn_000c3960"); char q[4]; };
struct D : Bs { M8 m; Ptr a, b; virtual ~D(); };
D::~D() {}
// as ._ZN1DD0Ev 000dab80
// as ._ZN1DD1Ev 000daa7c
// as ._ZN1DD2Ev 000dac94
