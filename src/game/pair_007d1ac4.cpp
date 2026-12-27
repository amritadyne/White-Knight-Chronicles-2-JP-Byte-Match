#include "wkc2.h"
extern int g_007d1ac4_0[]; extern int g_007d1ac4_1[]; extern int g_007d1ac4_2[]; extern void* g_007d1ac4_3[];
extern "C" int fn_007d1ac4(u16 z, u16 k) { void* v; switch (k) { case 0: v = g_007d1ac4_0; break; case 1: v = g_007d1ac4_1; break; case 2: v = g_007d1ac4_2; break; default: v = 0; } g_007d1ac4_3[k] = v; return 0; }
