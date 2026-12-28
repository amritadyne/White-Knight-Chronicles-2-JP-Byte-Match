#include "wkc2.h"
struct V { virtual void v0(); virtual void v1(); virtual void go(float); }; struct S { u32 z; V* v; u32 b; char p[64]; u8 on, k; char q[2]; int st; };
extern "C" {
extern "C" void fn_005374d8(S* s, float f) { if (!s->v && !s->b) return; if (!s->on) return; if (s->k) { if (s->st == 3 || s->st == 5) s->v->go(10.0f); s->k = 0; } s->v->go(f); }
}
