#include "wkc2.h"
extern "C" struct S { char p[84]; u32 a, b; }; extern "C" u64 fn_000e1e88(S* s) { return ((u64)s->a << 32) + s->b; }
