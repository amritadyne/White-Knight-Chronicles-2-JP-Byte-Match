#include "wkc2.h"
extern "C" struct S { char p[4964]; u8 x[5][4]; }; extern "C" void fn_003974c4(S* s, u32 a, u8 b, u8 c) { if (a > 4) return; if ((u8)b > 2) return; s->x[a][(u8)b] = c; }
