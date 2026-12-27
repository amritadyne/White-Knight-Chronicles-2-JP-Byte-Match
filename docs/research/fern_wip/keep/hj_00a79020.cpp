#include "wkc2.h"
union Fc { u16 w[2]; float f; }; extern Fc e; extern const float t[8];
float f(float x, u32 i) { if (0.2679491937160492f < x) { x = (x * 1.7320507764816284f - 1.0f) / (1.7320507764816284f + x); i |= 1; } if (-e.f < x && x < e.f) ; else { const float g = x * x; x = (x + x * g * 0.5149751901626587f) / (1.0f + g * (0.8483080863952637f + g * 0.08280213922262192f)); } if (i & 2) x = -x; x += t[(i & 7)]; if (i & 8) x = -x; return x; }
// as ._Z1ffj 00a79020
