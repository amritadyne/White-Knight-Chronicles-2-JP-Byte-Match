#include "wkc2.h"
extern "C" float fn_005a3bc0(float, float);
extern "C" {
extern "C" int fn_005613b4(int a, float f) { float g = (float)a; float t = g * f; if (g >= 3.0f && t < 1.0f) t = 2.0f; return a - (int)fn_005a3bc0(0.0f, t); }
}
