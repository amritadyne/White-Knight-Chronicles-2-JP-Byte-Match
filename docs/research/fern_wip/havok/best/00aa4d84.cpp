#include "wkc2.h"
extern short g_0141b85c_[]; extern int g_0141b6d8_[];
int f(int c) { int h = 0, l = 128; if (c >= -6144) { if (c > 6144) c = 6144; int n = __builtin_abs(c); l = n & 127; h = n >> 7; if (c >= 0) { l += 128; h += 48; } else { l = 128 - l; h = 48 - h; } } return g_0141b85c_[l] * g_0141b6d8_[h] >> 12; }
// as ._Z1fi 00aa4d84
