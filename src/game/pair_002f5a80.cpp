#include "wkc2.h"
inline bool Bl(s64 v) { return v; } struct F { u64 a:35; u64 b:1; u64 c:28; }; struct F1 { u64 a:1; u64 b:63; }; struct S { char p[704]; F f; }; struct X { char p[578656]; F1 f; }; struct G { char p[128]; X* x; char q[32]; void* w; }; struct G2 { char p[120]; void* w; }; struct R { u32 z[2]; bool a; char q[3]; bool b; }; extern "C" { extern G* g_002f5a80_0; extern G2* g_002f5a80_1; bool fn_000f9514(X*); void fn_00bc5340(void*); void fn_000deec4(void*); }inline bool Bx(int v) { return v; } 
extern "C" {
extern "C" void fn_002f5a80(S* s, int a, R* r) { X* x = g_002f5a80_0->x; if (Bx(s->f.b) || fn_000f9514(x)) { fn_00bc5340(g_002f5a80_1->w); if (g_002f5a80_0->w) fn_000deec4(g_002f5a80_0->w); if (Bl(x->f.a)) s->f.b = 1; } else { r->a = 1; r->b = 0; } }
}
