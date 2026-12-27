#include "wkc2.h"
extern "C" { extern float g_0141b64c_[]; }
static float __attribute__((noinline)) stub_00a78490(float, float) { float r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static inline float cl(float x) { if (x < 0.0f) x = 0.0f; else if (x > 1.0f) x = 1.0f; return x; }
float f(float t, float a, float b, float lo, float hi, float k) { a = cl(a); b = cl(b); if (lo < 0.0f) lo = 0.0f; if (lo > hi) hi = lo; if (lo >= t) return a; if (hi < t) return b; if (k == 0.0f) return a + (b - a) * (t - lo) / (hi - lo); if (a < b) k = -k; k *= g_0141b64c_[0]; float e = stub_00a78490(10.0f, k); float g = stub_00a78490(10.0f, k * (t - lo) / (hi - lo)); return b + (a - b) * (g - e) / (1.0f - e); }
// as ._Z1fffffff 00a81504
