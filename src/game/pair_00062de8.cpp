#include "wkc2.h"
struct SV { int t, v; }; extern u32 g_01498f24; extern "C" { u32 fn_0003f9e4(SV*); float fn_0003fa18(SV*); void fn_0004ddf0(u32, u32, u32, float, float, float, float); }
extern "C" int fn_00062de8(SV* v) { u32 m = g_01498f24; SV* a1 = v + 1; SV* a2 = a1 + 1; SV* a3 = a2 + 1; SV* a4 = a3 + 1; if (m) { u32 h = fn_0003f9e4(v); u32 i = fn_0003f9e4(a1); float x = fn_0003fa18(a2); float y = fn_0003fa18(a3); float z = fn_0003fa18(a4); fn_0004ddf0(m, h, i, x, y, z, fn_0003fa18(a4 + 1)); } return 0; }
