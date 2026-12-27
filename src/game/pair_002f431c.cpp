#include "wkc2.h"
struct G { char p[120]; void* g; }; extern G* g_002f431c_0; extern "C" void fn_0001903c(void*, int, int, float, float, float, float, float, u32);
extern "C" void fn_002f431c(void* z, s64 k) { fn_0001903c(g_002f431c_0->g, 1, (int)k, 1.0f, 0.0f, 0.0f, 0.0f, 1.0f, -1); }
