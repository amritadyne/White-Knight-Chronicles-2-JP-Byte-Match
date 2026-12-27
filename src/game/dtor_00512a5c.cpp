#include "wkc2_ref.h"

extern "C" void fn_0052f048(void*);
struct Bs_00512a5c { virtual ~Bs_00512a5c() __asm__("fn_00536340"); char p[480]; };
struct D_00512a5c : Bs_00512a5c { void* p; u8 on; virtual ~D_00512a5c(); };
D_00512a5c::~D_00512a5c() { if (on == 1) { if (p) fn_0052f048(p); p = 0; } }
// as ._ZN10D_00512a5cD1Ev 00512a5c
