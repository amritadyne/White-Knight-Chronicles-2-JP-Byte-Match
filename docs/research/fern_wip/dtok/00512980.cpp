#include "wkc2_ref.h"

extern "C" void fn_0052f048(void*);
extern "C" void fn_005362bc(void*, u32);
struct Bs { virtual ~Bs() __asm__("fn_00536340"); char p[480]; };
struct D : Bs { void* p; u8 on; char q[36]; virtual ~D(); void operator delete(void* p) { fn_005362bc(p, 528); } };
D::~D() { if (on == 1) { if (p) fn_0052f048(p); p = 0; } }
// as ._ZN1DD0Ev 00512980
