#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" float fn_00bc2f20(float, float); 
extern "C" float fn_00215d7c(vf4 v, float a) { const float* p = (const float*)(u32)&v; float d = fn_00bc2f20(p[0], p[2]) - a; if (__builtin_fabsf(d) > 3.14159265f) { if (d >= 0.0f) return -(6.2831853f - d); return d + 6.2831853f; } return d; }
