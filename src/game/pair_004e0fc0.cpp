#include "wkc2.h"
extern "C" void fn_0003fab4(void*, int); struct G { char p[4]; u32 z : 3; u32 b : 1; u32 y : 28; }; struct GG { int a, b; G* g; }; extern GG g_004e0fc0_0;
extern "C" int fn_004e0fc0(void* s) { if (g_004e0fc0_0.g->b & 1) fn_0003fab4(s, 1); else fn_0003fab4(s, 0); return 1; }
