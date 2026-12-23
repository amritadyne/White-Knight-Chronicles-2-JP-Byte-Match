#include "wkc2_ref.h"

struct Ex_002d51d0 {};
struct T_002d51d0 { u32 a, b, c; u32 al(u32) throw(); };
u32 T_002d51d0::al(u32 k) throw() { u32 n = k + c; if (b > n) c = n; else throw Ex_002d51d0(); return k; }
// as ._ZN10T_002d51d02alEj 002d51d0
