#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { void fn_0004e784(void*, int, int, s16); void fn_00050414(void*, int, int, s16, float, int); void fn_0004fe94(void*, int, int, float); void fn_0004fbe4(void*, int, int, float, float, int); }
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
extern "C" void fn_00676814(void* p, int a, int b, int x, int k) { fn_0004e784(p, a, b, x); if (k == 0) fn_00050414(p, a, b, x + 20, 0.05f, 4); else fn_00050414(p, a, b, x - 20, 0.05f, 4); fn_0004fe94(p, a, b, 1.0f); fn_0004fbe4(p, a, b, 0.0f, 0.06f, 8); }
extern "C" void fn_00676bd8(void* p, int a, int b, int x, int k) { fn_0004e784(p, a, b, x); if (k == 0) fn_00050414(p, a, b, x + 20, 0.05f, 4); else fn_00050414(p, a, b, x - 20, 0.05f, 4); fn_0004fe94(p, a, b, 1.0f); fn_0004fbe4(p, a, b, 0.0f, 0.06f, 8); }
