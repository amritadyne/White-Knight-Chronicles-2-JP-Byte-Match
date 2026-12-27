#include "wkc2.h"
extern "C" { extern u32 g_any; struct P { char p[20]; u32 b : 29; u32 lo : 3; }; P* __attribute__((noinline)) stub_0004eb20(void*, int, int, int) { g_any++; return (P*)g_any; }
extern "C" int fn_0004edb8(void* a, int b, int c, int d, u32 v) { P* p = stub_0004eb20(a, b, c, d); if (p) { p->b = v; return 1; } return 0; } }
