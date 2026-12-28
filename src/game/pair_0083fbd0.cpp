#include "wkc2.h"
struct V { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual u32 v4(); virtual void v5(); virtual u32 v6(); }; struct R { u32 c, a, b; u16 z; u8 f; }; struct S { char p[4420]; void* h; }; extern "C" void fn_008795e8(void*, R, u8);
extern "C" {
extern "C" void fn_0083fbd0(S* s, V* v, void* c, u8 d) { if (!v || !c || !s->h) return; R r; r.z = 0; r.f = 1; r.c = (u32)c; r.a = v->v6(); r.b = v->v4(); fn_008795e8(s->h, r, d); }
}
