#include "wkc2.h"
struct Q { char p[21216]; char q; }; struct G { char p[856012]; Q* r; }; struct GG { char p[128]; G* g; }; struct V { u16 a, b; u32 c; }; extern "C" { extern GG* g_0033ed2c_0; u8 fn_000fa5b0(G*); u8 fn_00105118(G*, V*); void fn_0003fab4(void*, u8); }
extern "C" {
extern "C" int fn_0033ed2c(void* s) { G* g = g_0033ed2c_0->g; char* q = g->r ? &g->r->q : 0; if (!(!q)) { if (!(fn_000fa5b0(g))) { V v; v.a = 0; v.c = 0; fn_0003fab4(s, fn_00105118(g, &v)); } else { fn_0003fab4(s, 1); } } else { fn_0003fab4(s, 1); } return 1; }
}
