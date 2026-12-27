#include "wkc2.h"
struct SV { int t, v; }; extern "C" { u32 fn_00041b4c(SV*); float fn_00041b94(SV*); const char* fn_00041bd0(SV*); u32 fn_0003f3ec(const char*, const char*); }
struct R { u32 a; u32 b; union { u32 c; char x[4]; }; }; struct G { int on; R* l; int m; int n; }; extern G* g_014faa38;
template <class T> static inline void st(T& a, u32 b) { a = (T)b; }
extern "C" int fn_0042f410(SV* v) { if (!g_014faa38->on || !g_014faa38->l || !g_014faa38->m) return 0; R* r = (R*)((u32)g_014faa38->n * 12 + (u32)g_014faa38->l); u32 a = fn_00041b4c(v++); u32 b = fn_00041b4c(v++); u32 c = fn_00041b4c(v); st(r->a, a); st(r->c, b); st(r->b, c); g_014faa38->n++; return 1; }
