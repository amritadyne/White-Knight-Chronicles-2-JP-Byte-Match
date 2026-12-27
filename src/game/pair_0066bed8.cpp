#include "wkc2.h"
extern "C" struct S { char p[348]; u32 a, b; }; extern "C" u32 fn_0066bed8(S* s, int k) { u32 r = 125; if (k == 0) r = s->a; else if (k == 1) r = s->b; return r; }
