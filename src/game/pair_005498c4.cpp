#include "wkc2.h"
extern "C" struct R { u8 b[32]; }; extern R g_005498c4_0[]; extern "C" void fn_005498c4(u32 i, const R* p) { if (p) __builtin_memcpy(&g_005498c4_0[i], p, 32); }
