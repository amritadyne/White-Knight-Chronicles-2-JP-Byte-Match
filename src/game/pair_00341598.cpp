#include "wkc2.h"
struct G { char p0[116]; void* p; }; extern G* g_00341598_0; extern "C" int fn_00bc53c0(void*); extern "C" void fn_0003fab4(void*, int);
extern "C" int fn_00341598(void* s) { u32 k = fn_00bc53c0(g_00341598_0->p); int r = 0; if (k - 1 > 2) r = 1; fn_0003fab4(s, r); return 1; }
