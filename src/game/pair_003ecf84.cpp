#include "wkc2.h"
struct V { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual u32 id(); }; struct R { char p[82]; u16 v; }; struct S1 { char p[76]; void* t; }; struct S0 { u32 z[2]; S1* s; }; struct G { char p[108]; S0* o; }; extern "C" { extern G* g_003ecf84_0; R* fn_004682e4(void*, u32, int); } struct A6 { u32 t[6]; void clr() { t[0] = 0; t[1] = 0; t[2] = 0; t[3] = 0; t[4] = 0; t[5] = 0; } }; struct A4 { u16 t[4]; void clr() { t[0] = 0; t[1] = 0; t[2] = 0; t[3] = 0; } }; struct S { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual u32 id(); u32 y[2]; u16 a, b; u8 c[8]; A6 d; A4 e; void clr() { c[1] = 0; c[2] = 0; c[3] = 0; c[7] = 0; c[0] = 0; d.clr(); e.clr(); } };
extern "C" {
extern "C" void fn_003ecf84(S* s, int k) { if (k) { void* t = g_003ecf84_0->o->s->t; R* r = fn_004682e4(t, s->id(), 0); if (r) s->a = r->v; s->b = 0; } s->clr(); }
}
