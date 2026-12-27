#include "wkc2.h"
struct SV { int t, v; }; struct R { u32 a, b, c, d; }; struct G { int on; char z[12]; R* l; int m; int n; }; extern G* g_014faa38; extern "C" { u32 fn_00041b4c(SV*);
extern "C" int fn_0042f2e4(SV* v) { if (!g_014faa38->on || !g_014faa38->l || !g_014faa38->m) return 0; R* r = (R*)((u32)g_014faa38->n * 16 + (u32)g_014faa38->l); u32 a = fn_00041b4c(v++); u32 b = fn_00041b4c(v++); u32 c = fn_00041b4c(v++); u32 d = fn_00041b4c(v); r->a = a; r->b = b; r->c = c; r->d = d; g_014faa38->n++; return 1; } }
