#include "wkc2.h"
extern "C" void fn_0075b594(void*, s16 a, int k, s16 n, s16* p, s16* q, s16* r) { if (k == 0) { if (a <= n) *p = a; else *p = n; *q = 0; if (n > 3) *r = 3; else *r = n; } else if (k == 1) { if (n <= 3) { *q = 0; *p = a; *r = n; } else { *q = k; if (!(a > n - 4)) { *p = a; } else { *p = n - 4; } *r = n - 4; } } ++*r; }
