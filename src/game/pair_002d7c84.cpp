#include "wkc2.h"
extern "C" void fn_002d7c84(float a, float b, float c, float d, float e, float f, float* o, float* o2) { float r = 1.0f / e, q = 1.0f / d, s = 1.0f / f, p = 1.0f / c; float t = 2.0f * (q - p); float u = (s - r) * (b - a) / t; float v = (a * (2.0f * q - s - r) - b * (2.0f * p - s - r)) / t; *o = v - u; *o2 = u + v; }
