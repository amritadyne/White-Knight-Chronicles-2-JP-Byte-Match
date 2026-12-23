#include "wkc2_ref.h"

struct Ex {};
struct T { u32 a, b, c; u32 al(u32) throw(); };
u32 T::al(u32 k) throw() { u32 n = k + c; if (b > n) c = n; else throw Ex(); return k; }
// as ._ZN1T2alEj 002d51d0
