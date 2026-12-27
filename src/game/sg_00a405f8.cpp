#include "wkc2.h"
struct Mt_00a405f8 { int m[626]; }; Mt_00a405f8 g_0141abd4_; 
void f_00a405f8(const u32* k, u32 n) { if (n > 623) n = 623; g_0141abd4_.m[625] = 623; u32 v = -1; g_0141abd4_.m[0] = v; for (int i = 0; i < 624; i++) { if (n) { v ^= *k; n--; k++; } v = ((v << 5) | (v >> 27)) * 69069; g_0141abd4_.m[i + 1] = v; } }
// as ._Z10f_00a405f8PKjj 00a405f8
