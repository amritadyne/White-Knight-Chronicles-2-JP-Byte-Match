#include "wkc2_ref.h"

struct Ex {};
struct T { u32 a, b, c; void al() throw(); };
void T::al() throw() { u32 n = (c + 15) & ~15; if (b > n) c = n; else throw Ex(); }
// as ._ZN1T2alEv 002d515c
