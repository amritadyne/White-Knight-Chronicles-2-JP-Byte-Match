#include "wkc2.h"
struct H { u32 a, b, c; }; struct C { u32 a, b; }; struct G { char p[352]; int n; void* v; u32 y[2]; u32 w; u32 y2[2]; int z; }; extern "C" { extern G* g_0037b4d8_0; int fn_00041b4c(C*); u32 fn_00041bd0(C*); H fn_0002b48c(int); void* fn_0002b9a0(H, u32, int); void fn_00bc2f30(void*, int, u32); }
extern "C" {
extern "C" int fn_0037b4d8(C* s) { int n = fn_00041b4c(s++); fn_00041b4c(s++); u32 w = fn_00041bd0(s); g_0037b4d8_0->z = 0; g_0037b4d8_0->n = n; g_0037b4d8_0->v = 0; H h = fn_0002b48c(4); if (g_0037b4d8_0->n) { u32 m = g_0037b4d8_0->n * 32; g_0037b4d8_0->v = fn_0002b9a0(h, m, 0); fn_00bc2f30(g_0037b4d8_0->v, 0, m); } g_0037b4d8_0->w = w; return 1; }
}
