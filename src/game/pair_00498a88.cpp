#include "wkc2.h"

extern "C" int fn_00498a88(int z, u32* a, u32* b, u32 n, float f, float g) { if (!a || !b) return 0; int s = 0; for (u32 i = 0; i < n; i++) s += b[i]; float t = s; u32 m = (int)(t * f); int lo = 0, hi = 0; for (u32 i = 0; i < n; i++) { if (b[i] > m) lo += b[i]; else hi += b[i]; } float k = 1.0f; if (lo > 0 && g > 0.0f) k = (t - g * hi) / (g * lo);  for (u32 i = 0; i < n; i++) { u32 v = b[i]; if (m < v || (g <= 0.0f && lo == 0)) a[i] = (int)(k * v); else { float y = g > 0.0f ? 1.0f : 0.0f; a[i] = (int)(y * v); } } return 1; }
