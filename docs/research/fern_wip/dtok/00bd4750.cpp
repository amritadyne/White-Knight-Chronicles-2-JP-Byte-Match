#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" void fn_010591e8(void*);
extern "C" void fn_010593e8(void*);
extern "C" void fn_010593a8(void*);
struct Rt { virtual ~Rt() {} };
struct Em : Rt {};
struct Bs : Em { virtual ~Bs() {} char q[10620]; };
struct D : Bs { char m[1348]; void* mo; void* t; int z[3]; u8 on; virtual ~D(); };
D::~D() { on = 0; if (mo) fn_010591e8(m); if (t) { fn_010593e8(t); fn_010593a8(t); t = 0; } }
// as ._ZN1DD0Ev 00bd4750
// as ._ZN1DD1Ev 00bd4818
