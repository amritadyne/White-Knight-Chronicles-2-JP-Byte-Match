#include "wkc2.h"
extern "C" { extern float g_0141b64c_[]; }
extern "C" float  fn_00a78490(float, float);
static inline float cl(float x) { if (x < 0.0f) x = 0.0f; else if (x > 1.0f) x = 1.0f; return x; }
float f_00a81504(float t, float a, float b, float lo, float hi, float k) { a = cl(a); b = cl(b); if (lo < 0.0f) lo = 0.0f; if (lo > hi) hi = lo; if (lo >= t) return a; if (hi < t) return b; if (k == 0.0f) return a + (b - a) * (t - lo) / (hi - lo); if (a < b) k = -k; k *= g_0141b64c_[0]; float e = fn_00a78490(10.0f, k); float g = fn_00a78490(10.0f, k * (t - lo) / (hi - lo)); return b + (a - b) * (g - e) / (1.0f - e); }
// as ._Z10f_00a81504ffffff 00a81504
