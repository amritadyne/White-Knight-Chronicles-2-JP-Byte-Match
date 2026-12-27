#include "wkc2.h"
extern "C" float fn_00bc36f0(float, int);
extern "C" float fn_000450fc(float* p, float a, s16 k, float b) { if (*p > 3.14159274f) *p = 0; *p = b * a + *p; if (*p > 3.14159274f) *p -= 3.14159274f; return fn_00bc36f0(*p, 0) * (float)k; }
