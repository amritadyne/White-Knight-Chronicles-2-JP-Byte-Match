#include "wkc2.h"

extern "C" int fn_0006e7ec(float a, float b, float t) { float d = a - b; if (d == 0.0f) return 0; if (d > 3.14159274f) d -= 6.28318548f; if (d < -3.14159274f) d += 6.28318548f; if (d > t) return 1; if (d < -t) return -1; return 0; }
