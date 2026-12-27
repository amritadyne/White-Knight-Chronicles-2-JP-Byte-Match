#include "wkc2.h"
static inline float sq(float x) { return x * x; } struct S { char p[1816]; float r[3]; };
extern "C" u32 fn_00426ed4(S* s, float d) { for (int i = 0; i < 3; i++) if (s->r[i] * s->r[i] >= d) return i; return 2; }
