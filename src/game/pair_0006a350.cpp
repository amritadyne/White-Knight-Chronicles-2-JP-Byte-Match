#include "wkc2.h"
struct S { volatile u64 a, b; };
extern "C" u32 fn_0006a350(S* s) { if (s->a) return (u32)((float)s->b / (float)s->a * 100.0f); return 0; }
