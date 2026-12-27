#include "wkc2.h"
struct SV { int t, v; }; extern "C" { u32 fn_00041b4c(SV*); float fn_00041b94(SV*); const char* fn_00041bd0(SV*); u32 fn_0003f3ec(const char*, const char*); }
struct R { u32 a; float b, c; }; struct G { void* on; char z[36]; R* l; int m; int n; }; extern G* g_014faa38;
extern "C" int fn_0042f9e8(int v0) { SV* v = (SV*)v0; if (!g_014faa38->on || !g_014faa38->l || !g_014faa38->m) return 0; { R* r = (R*)((int)((u32)g_014faa38->n * 12) + (int)g_014faa38->l); SV* v1 = v + 1; int a = fn_00041b4c(v); float b = fn_00041b94(v1); float c = fn_00041b94(v1 + 1); ((R*)r)->a = a; ((R*)r)->b = b; ((R*)r)->c = c; g_014faa38->n++; return 1; } return 0; }



