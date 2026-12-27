#include "wkc2.h"
struct S { char p[40]; float v, d; };
extern "C" float fn_005a8c90(S* s, float a, float b) { float t; if (s->d == 0.0f) t = 1.0f; else t = (a - b) / s->d; return s->v - t * (s->v - 1.0f); }
