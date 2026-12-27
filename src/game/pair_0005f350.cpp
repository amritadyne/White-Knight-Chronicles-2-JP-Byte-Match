#include "wkc2.h"
extern "C" { u32 fn_0003f9e4(void*); u32 fn_0005a71c(void*, u32, u32, u32, int); struct S { u32 a, b; }; struct G { void* a; u32* b; }; extern G g_0005f350_0;
extern "C" int fn_0005f350(S* s) { void* o = g_0005f350_0.a; if (o) { u32 a = fn_0003f9e4(s++); u32 b = fn_0003f9e4(s++); u32 c = fn_0003f9e4(s++); int d = fn_0003f9e4(s++); int e = fn_0003f9e4(s); u32 r = fn_0005a71c(o, a, b, c, d); if (e >= 0) { if (g_0005f350_0.b) g_0005f350_0.b[e] = r; } } return 0; } }
