#include "wkc2.h"
extern "C" void fn_0003fab4(void*, int); struct G { char p[23556]; u8 b; }; struct GG { char p[120]; G* g; }; extern GG* g_004e750c_0;
extern "C" int fn_004e750c(void* s) { if (g_004e750c_0->g->b) fn_0003fab4(s, 1); else fn_0003fab4(s, 0); return 1; }
