#include "wkc2.h"
enum ZE0_ { ZE0__a = 0, ZE0__b = 0xffffffffu };

struct C2 { u32 a, b; }; struct E { int a, b; ZE0_ h; bool on; }; struct G { char p[344]; void* volatile a; u32 z[3]; E* e; u32 max; u32 n; }; extern "C" { extern G* g_0048590c_0; int fn_00041b4c(C2*); const char* fn_00041bd0(C2*); u32 fn_0003f3ec(const char*, const char*); } inline E* nx() { G* g = g_0048590c_0; return &g->e[g->n]; }
extern "C" {
extern "C" int fn_0048590c(C2* s) { int r = 0; if (!g_0048590c_0->a || !g_0048590c_0->e || !g_0048590c_0->max || g_0048590c_0->n >= g_0048590c_0->max) return r; int a = fn_00041b4c(s++); int b = fn_00041b4c(s++); const char* c = fn_00041bd0(s); E* e = &g_0048590c_0->e[g_0048590c_0->n]; e->a = a; e->b = b; e->h = (ZE0_)(fn_0003f3ec(c, c)); e->on = 0; g_0048590c_0->n++; return 1; }
}
