#include "wkc2.h"
struct SV { int t, v; }; extern "C" { u32 fn_00041b4c(SV*); float fn_00041b94(SV*); const char* fn_00041bd0(SV*); u32 fn_0003f3ec(const char*, const char*); }
struct R { u32 a, b, c; }; struct G { int on; char z[52]; R* l; int m; int n; }; extern G* g_014fad84;
extern "C" int fn_0049912c(SV* v) { if (!g_014fad84->on || !g_014fad84->l || !g_014fad84->m) return 0; { R* r = (R*)((u32)g_014fad84->n * 12 + (u32)g_014fad84->l); u32 a = fn_00041b4c(v++); u32 b = fn_00041b4c(v++); u32 c = fn_00041b4c(v); r->a = a; r->b = b; r->c = c; g_014fad84->n++; return 1; } return 0; }
