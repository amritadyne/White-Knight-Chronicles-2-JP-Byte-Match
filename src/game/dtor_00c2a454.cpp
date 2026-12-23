#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" void fn_00bc3740(void*);
struct Ptr_00c2a454 { void* p; ~Ptr_00c2a454() { if (p) { fn_00bc3740(p); p = 0; } } };
struct Bs_00c2a454 { virtual ~Bs_00c2a454() __asm__("fn_000c3960"); char q[4]; };
struct D_00c2a454 : Bs_00c2a454 { Ptr_00c2a454 a, b, c; virtual ~D_00c2a454(); };
D_00c2a454::~D_00c2a454() {}
// as ._ZN10D_00c2a454D0Ev 00c2a454
// as ._ZN10D_00c2a454D1Ev 00c2a590
