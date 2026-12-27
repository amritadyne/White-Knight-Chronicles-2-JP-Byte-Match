#include "wkc2_ref.h"

extern "C" void fn_0052f048(void*);
extern "C" void fn_005362bc(void*, u32);
struct Bs_00512980 { virtual ~Bs_00512980() __asm__("fn_00536340"); char p[480]; };
struct D_00512980 : Bs_00512980 { void* p; u8 on; char q[36]; virtual ~D_00512980(); void operator delete(void* p) { fn_005362bc(p, 528); } };
D_00512980::~D_00512980() { if (on == 1) { if (p) fn_0052f048(p); p = 0; } }
// as ._ZN10D_00512980D0Ev 00512980
