#include "wkc2.h"
struct G { void* a; void* b; }; extern G* g_0033721c_0; extern "C" int fn_002e9830(void*); extern "C" void* fn_0016820c(void*, u32);
extern "C" void* fn_0033721c(int k) { void* o = g_0033721c_0->b; if (!o) return 0; if (k == -1) k = fn_002e9830(g_0033721c_0->a); return fn_0016820c(o, k); }
