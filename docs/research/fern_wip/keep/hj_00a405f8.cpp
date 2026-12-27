#include "wkc2.h"
extern u32 g_0141abd4_[]; struct Mt { u32 m[624]; int n; char z[4]; }; extern Mt g_0141abd4x_;
void f(const u32* k, u32 n) { if (n > 623) n = 623; u32* m = g_0141abd4_; m[625] = 623; u32 v = -1; m[0] = v; for (int i = 0; i < 624; i++) { if (n) { v ^= *k; n--; k++; } v = ((v << 5) | (v >> 27)) * 69069; m[i + 1] = v; } }
// as ._Z1fPKjj 00a405f8
