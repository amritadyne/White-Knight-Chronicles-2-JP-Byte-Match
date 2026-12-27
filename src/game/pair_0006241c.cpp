#include "wkc2.h"
#include "wkc2.h"
struct SV { int t, v; }; extern "C" { extern void* g_01498f24; u32 fn_0003f9e4(SV*); float fn_0003fa18(SV*); void fn_000505d8(void*, u32, u32, s16, s16, s16, s16, float, u32); void fn_000506a0(void*, u32, u32, s16, s16, float, u32); }
extern "C" int fn_0006241c(SV* v, int n) { void* m = g_01498f24; if (m) { u32 a = fn_0003f9e4(v++); u32 b = fn_0003f9e4(v++); if (n > 7) { int c = fn_0003f9e4(v++), d = fn_0003f9e4(v++), e = fn_0003f9e4(v++), f = fn_0003f9e4(v++); float g = fn_0003fa18(v++); fn_000505d8(m, a, b, c, d, e, f, g, fn_0003f9e4(v)); } else { int c = fn_0003f9e4(v++), d = fn_0003f9e4(v++); float g = fn_0003fa18(v++); fn_000506a0(m, a, b, c, d, g, fn_0003f9e4(v)); } } return 0; }
