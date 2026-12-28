#include "wkc2.h"
inline bool Bl(s64 v) { return v; } struct F { u8 a:1; u8 b:7; }; struct R { char p[1009]; F f; }; struct O { R* r; }; struct S { char p[4512]; O* o; }; struct W { char p[4728]; u32 x; }; struct G { u32 z; W* w; }; extern "C" { extern G* g_0083e5e8_0; void fn_00bc8ec0(u32*, O*); void fn_00bc8ee0(u32*, u8, void*); }
extern "C" {
extern "C" int fn_0083e5e8(S* s, u8 a, void* b) { O* o = s->o; if (!o || !o->r || !Bl(o->r->f.a)) return 0; u32* x = &g_0083e5e8_0->w->x; fn_00bc8ec0(x, o); fn_00bc8ee0(x, a, b); return 1; }
}
