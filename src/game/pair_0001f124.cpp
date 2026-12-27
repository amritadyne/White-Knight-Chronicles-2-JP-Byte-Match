#include "wkc2.h"
#include "wkc2.h"
struct S { char z[20096]; int m; }; extern "C" int fn_00bc3230(int);
extern "C" int fn_0001f124(S* s, int m) { int k; switch (m) { case 0: k = 3; break; case 1: k = 16; break; case 2: k = 17; break; case 3: k = 18; break; default: return 0; } if (fn_00bc3230(k) < 0) return 0; s->m = m; return 1; }
