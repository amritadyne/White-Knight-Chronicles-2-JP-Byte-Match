#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" void fn_00bc3740(void*);
struct Ptr_004d2948 { void* p; ~Ptr_004d2948() { if (p) { fn_00bc3740(p); p = 0; } } };
struct Bs_004d2948 { virtual ~Bs_004d2948() __asm__("fn_000c3960"); char q[8]; };
struct D_004d2948 : Bs_004d2948 { Ptr_004d2948 a, b; virtual ~D_004d2948(); };
D_004d2948::~D_004d2948() {}
// as ._ZN10D_004d2948D0Ev 004d2948
