#include "wkc2.h"

extern "C" void fn_007e5040(void* z, float* p, float t, float d) { if (d == 0.0f) return; float v = *p; float a = t - v; if (a < 0.0f) a = -a; if (a < d) *p = t; else if (v < t) *p = v + d; else if (v > t) *p = v - d; }
