#include "wkc2.h"
struct E { u8 k; char p[7]; }; extern const E ta[];
extern "C" const E* fn_004a5b44(int x) { if (!x) return 0; int lo = 0, hi = 13; while (lo <= hi) { int m = lo + (hi - lo + 1) / 2; const E* e = &ta[m]; if (e->k == x) return e; if (e->k > (u32)x) hi = m - 1; else lo = m + 1; } return 0; }
