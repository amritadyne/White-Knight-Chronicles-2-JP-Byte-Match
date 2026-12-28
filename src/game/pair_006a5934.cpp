#include "wkc2.h"

extern "C" {
extern "C" void fn_006a5934(float a, float* p, float s) { if (s == 0.0f) return; float c = *p; float t = a; if (a < 0.0f) t = a + 6.28318548f; if (c < 0.0f) c += 6.28318548f; float d = t - c; if (d > 3.14159274f) d -= 6.28318548f; if (d < -3.14159274f) d += 6.28318548f; if (__builtin_fabsf(d) > s) { if (d < 0.0f) *p = c - s; else *p = c + s; } else *p = t; }
}
