#include "wkc2.h"
struct G; struct P; struct V { int t, v; }; extern G* gg; extern "C" { u32 fn_0003f9e4(V*); void fn_0004db80(G*, u32, u32, u32, u16, u16); int fn_00062800(V* v) { if (gg) { G* t = gg; u32 a = (u32)fn_0003f9e4(v++); u32 b = (u32)fn_0003f9e4(v++); u32 c = (u32)fn_0003f9e4(v++); int d = fn_0003f9e4(v++); int e = fn_0003f9e4(v++); fn_0004db80(t, a, b, c, d, e); } return 0; } }
