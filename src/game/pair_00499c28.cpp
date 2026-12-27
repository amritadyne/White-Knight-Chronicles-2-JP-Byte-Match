#include "wkc2.h"
struct SV { int t, v; }; extern "C" { u32 fn_00041b4c(SV*); float fn_00041b94(SV*); const char* fn_00041bd0(SV*); u32 fn_0003f3ec(const char*, const char*); }
struct R { u32 a; void* b; union { u32 c; char x[4]; }; }; struct G { int on; char z[16]; R* l; int m; int n; }; extern G* g_014fad84;
extern "C" int fn_00499c28(SV* v) { if (!g_014fad84->on || !g_014fad84->l || !g_014fad84->m) return 0; { R* r = (R*)((u32)g_014fad84->n * 12 + (u32)g_014fad84->l); u32 a = fn_00041b4c(v++); const char* s = fn_00041bd0(v++); u32 c = fn_00041b4c(v); r->a = a; r->b = (void*)fn_0003f3ec(s, s); r->c = c; g_014fad84->n++; return 1; } return 0; }
