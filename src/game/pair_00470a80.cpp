#include "wkc2.h"
struct S { float x, y, z, r, h; };
#define D ((x - s->x) * (x - s->x) + (z - s->z) * (z - s->z) < s->r)
extern "C" int fn_00470a80(S* s, float x, float y, float z) { float a = s->y; float b = s->h; if (a > y || a + b < y) return 0; return D; }
