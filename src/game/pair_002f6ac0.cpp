#include "wkc2.h"
inline bool Bx(int v) { return v; } struct H { char p[578648]; int x; }; struct F { u64 a:35; u64 b:1; u64 c:28; bool on() const { return Bx(b); } }; struct S { char p[704]; F f; }; struct R { u32 z[2]; bool a; char q[3]; bool b; }; struct G { char p[128]; H* h; }; extern "C" { extern G* g_002f6ac0_0; bool fn_000f94a0(H*); int fn_000f91ec(); }
extern "C" {
extern "C" void fn_002f6ac0(S* s, int a, R* r) { H* h = g_002f6ac0_0->h; if (!s->f.on() && !fn_000f94a0(h)) { r->b = 0; r->a = 1; return; } if (h->x || fn_000f91ec()) s->f.b = 1; }
}
