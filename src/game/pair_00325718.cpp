#include "wkc2.h"
struct E { int a:13; u32 n:1; int r:18; char p[116]; }; struct Q { char p[284]; void* h; }; struct R { u32 z[2]; Q* q; }; struct GG { char p[108]; R* r; }; extern "C" { extern GG* g_00325718_0; E* fn_003f49ac(void*); } struct EE { bool f:1; u32 z:12; bool g:1; u32 y:18; char p[116]; };
extern "C" {
extern "C" int fn_00325718(void* s, int i) { if (i < 0) return 0; EE* e = (EE*)fn_003f49ac(g_00325718_0->r->q->h) + i; return e->f && e->g; }
}
