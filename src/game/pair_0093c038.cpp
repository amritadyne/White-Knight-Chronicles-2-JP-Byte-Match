#include "wkc2.h"
struct A { char p[24]; s8 x; u8 y; }; struct B { char p[24]; u32 z : 24, f : 1, w : 7; };
extern "C" int fn_0093c038(const A* a, const B* b) { if (!a || !b) return 0; if (a->y == 1 && ((const A*)b)->y == 2) return 0; if (a->x == 10 || a->x == 8) return b->f; return 1; }
