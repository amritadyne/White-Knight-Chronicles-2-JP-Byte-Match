#include "wkc2.h"

extern "C" float fn_0052f57c(float a, float b, float c) { if (c > a) c = a; if (b < 0.0f) b = 0.0f; if (c < b) return 0.0f; float x = b / a, y = c / a; return ((x * (x * x) - y * (y * y)) * (1.0f / 3.0f) + (x * x - y * y) * -0.5f) * 6.0f; }
