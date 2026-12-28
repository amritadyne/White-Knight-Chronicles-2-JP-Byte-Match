#include "wkc2.h"
struct F { u32 a:8; bool f:1; u32 b:23; }; struct E { char p[116]; F f; }; struct M { u16 a, b; }; struct S { char p[20]; M* m; }; extern "C" { E* fn_003f4c58(void*); void fn_00115e00(void*, bool, int, bool); struct G2 { char p[284]; void* m; }; struct G1 { char p[8]; G2* g; }; extern struct G { char p[108]; G1* g; char q[16]; void* x; }* g_0013cff4_0; }
extern "C" {
extern "C" void fn_0013cff4(S* s) {  __typeof__(s->m->b) he2_ = s->m->b; u16 a = s->m->a, b = he2_; E* e = fn_003f4c58(g_0013cff4_0->g->g->m); if (e) { bool f = a != 0; e->f.f = f; fn_00115e00(g_0013cff4_0->x, f, 0, b != 0); }  }
}
