#include "wkc2.h"
extern "C" struct G { u32 z[2]; void* h; }; extern "C" { extern G* g_004e45f0_0; void* fn_002aeebc(void*); int fn_002bdc64(void*); void fn_0003fab4(void*, int); } extern "C" { int fn_004e45f0(void* s) { int r = 1; void* h = g_004e45f0_0->h; if (h) { void* q = fn_002aeebc(h); if (q) { if ((u8)fn_002bdc64(q)) r = 0; } } fn_0003fab4(s, r); return 1; } } 
