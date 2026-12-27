#include "wkc2.h"
#include "wkc2.h"
#define PI 3.14159274f
#define PI2 6.28318548f
extern "C" float fn_0006e654(float a) { if (a < PI && a > -PI) return a; a += -PI2 * (float)(int)(a / PI2); if (a > PI) a -= PI2; if (a < -PI) a += PI2; return a; }
