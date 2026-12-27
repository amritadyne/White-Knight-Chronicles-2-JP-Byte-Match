#include "wkc2.h"
#include "wkc2.h"
extern "C" float sqrtf(float) __asm__("fn_00bc32b0"); struct S { char p0[284]; s16 mx, my; char p1[4]; s16 x, y; char p2[4]; float d; char p3[344]; u32 fl; };
extern "C" void fn_005cdfbc(S* s, s16 x, s16 y) { s->x = x; s->y = y; if (!(s->fl & 16)) { int m = s->mx; if (s->x >= m) s->x = m; int n = s->my; if (s->y >= n) s->y = n; } s->d = sqrtf(s->x * s->x + s->y * s->y); }
