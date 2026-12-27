#include "wkc2_ref.h"

extern "C" void fn_0052f048(void*);
struct Bs_00512b10 { virtual ~Bs_00512b10() __asm__("fn_00536340"); char p[480]; };
struct D_00512b10 : Bs_00512b10 { void* p; u8 on; virtual ~D_00512b10(); };
D_00512b10::~D_00512b10() { if (on == 1) { if (p) fn_0052f048(p); p = 0; } }
// as ._ZN10D_00512b10D1Ev 00512b10
