#include "wkc2_ref.h"

extern "C" void fn_0052f048(void*);
struct Bs { virtual ~Bs() __asm__("fn_00536340"); char p[480]; };
struct D : Bs { void* p; u8 on; virtual ~D(); };
D::~D() { if (on == 1) { if (p) fn_0052f048(p); p = 0; } }
// as ._ZN1DD1Ev 00512b10
