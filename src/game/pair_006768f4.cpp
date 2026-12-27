#include "wkc2.h"
#include "wkc2.h"
extern "C" { void fn_0004e784(void*, u32, u32, s16); void fn_00050414(void*, u32, u32, s16, float, int); void fn_0004fe94(void*, u32, u32, float); void fn_0004fbe4(void*, u32, u32, float, float, int); }
extern "C" void fn_006768f4(void* p, u32 a, u32 b, s16 x, int k) { if (k == 0) fn_0004e784(p, a, b, x + 20); else fn_0004e784(p, a, b, x - 20); fn_00050414(p, a, b, x, 0.05f, 8); fn_0004fe94(p, a, b, 0.0f); fn_0004fbe4(p, a, b, 1.0f, 0.06f, 4); }
