#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
struct Gx { char p[128]; u16 h; float f; }; extern Gx g_015090f8; int fn_0004db50(void*, int, int); void fn_00050358(void*, int, int, s16, s16, float, int);void __attribute__((noinline)) stub_006ad5c8(void* a, void* p, int b, int c) { g_any++; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int); }
extern "C" void fn_006aecd4(void* a, void* p, int b, int c, u8 d) { stub_006ad5c8(a, p, b, c); int w = fn_0004db50(p, b, c); int s = d == 0 ? -1 : 1; s16 t = w + g_015090f8.h * s; fn_00050358(p, b, c, (s16)w, (s16)t, g_015090f8.f, 4); }
