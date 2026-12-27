#include "wkc2_ref.h"

struct Ex_002d515c {};
struct T_002d515c { u32 a, b, c; void al() throw(); };
void T_002d515c::al() throw() { u32 n = (c + 15) & ~15; if (b > n) c = n; else throw Ex_002d515c(); }
// as ._ZN10T_002d515c2alEv 002d515c
