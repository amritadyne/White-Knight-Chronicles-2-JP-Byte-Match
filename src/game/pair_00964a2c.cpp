#include "wkc2.h"
extern "C" struct S { int z; int a; char* b; }; extern "C" u32 fn_00964a2c(S* s, int n) { int o = s->a; s->a = o + n; return (u32)(s->b + o); }
