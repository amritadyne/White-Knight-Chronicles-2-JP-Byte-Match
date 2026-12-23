#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" void fn_00bc3740(void*);
struct Ptr { void* p; ~Ptr() { if (p) { fn_00bc3740(p); p = 0; } } };
struct Bs { virtual ~Bs() __asm__("fn_000c3960"); char q[68]; };
struct D : Bs { Ptr a, b, c; virtual ~D(); };
D::~D() {}
// as ._ZN1DD0Ev 00c27b24
// as ._ZN1DD1Ev 00c279f8
