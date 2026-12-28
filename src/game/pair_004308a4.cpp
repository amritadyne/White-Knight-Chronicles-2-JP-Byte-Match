#include "wkc2.h"
struct E { u32 a, b; union { u32 c; char c__[4]; }; }; struct G { u32 z; int n; char p[48]; u32 o; u32 z2; E* e; }; struct AR { u32 t, v; }; extern "C" { extern G* g_004308a4_0; u32 fn_00041b4c(AR*); }
extern "C" {
extern "C" int fn_004308a4(AR* a) { u32 x = fn_00041b4c(a++); u32 y = fn_00041b4c(a++); u32 z = fn_00041b4c(a); G* g = g_004308a4_0; int n = g->n; E* e = &g->e[n]; e->c = g->o + y * 4; e->a = x; e->b = z; e->b = z; e->b = z; g->n = n + 1; return 1; }
}
