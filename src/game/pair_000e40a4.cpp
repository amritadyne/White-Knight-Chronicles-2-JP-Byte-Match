#include "wkc2.h"
extern "C" { float fn_000e1ef8(); void fn_00bc4a30(int, float, float); } struct S { char p[44]; int h; }; extern "C" { static inline float cl(float v, float a, float b) { return v < a ? a : v > b ? b : v; } void fn_000e40a4(S* s, float a, float b) { float c = a; if (c < 0.0f) c = 0.0f; else if (c > 1.0f) c = 1.0f; fn_00bc4a30(s->h, c * fn_000e1ef8(), b); } } 
