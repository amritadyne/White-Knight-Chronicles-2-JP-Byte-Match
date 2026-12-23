#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" void fn_00bc3740(void*);
struct Ptr_00c27b24 { void* p; ~Ptr_00c27b24() { if (p) { fn_00bc3740(p); p = 0; } } };
struct Bs_00c27b24 { virtual ~Bs_00c27b24() __asm__("fn_000c3960"); char q[68]; };
struct D_00c27b24 : Bs_00c27b24 { Ptr_00c27b24 a, b, c; virtual ~D_00c27b24(); };
D_00c27b24::~D_00c27b24() {}
// as ._ZN10D_00c27b24D0Ev 00c27b24
// as ._ZN10D_00c27b24D1Ev 00c279f8
