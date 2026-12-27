#include "wkc2.h"
struct S { int z[9]; int t[4][8]; };
extern "C" int fn_0055e764(S* s, u32 i, u32* a, int* b) { u32 x = i >> 16; u32 y = i & 0xfffff; bool r = s->t[x][y] != 0; if (r) { if (a) *a = x; if (b) *b = y; } else { if (a) *a = 0; if (b) *b = -1; } return r; }
