#include "wkc2.h"
struct S { char p[39656]; int k; };
extern "C" void fn_006ecea8(S* s, int k) { int r = -1; switch (k) { case 0: r = 1; break; case 1: r = 2; break; case 2: r = 3; break; case 3: r = 4; break; } s->k = r; }
