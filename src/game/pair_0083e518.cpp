#include "wkc2.h"
inline bool Bx(u8 v) { return v; }
struct QQ { char p[1008]; u64 a:8; u64 f:1; u64 b:55; }; struct R { QQ* q; }; struct S { char p[4512]; R* r; u32 z; u64 a:13; u64 f:1; u64 b:50; u32 y; u8 z2; u8 k; }; struct H { char p[4728]; char m[4]; }; struct G { u32 z; H* h; }; extern "C" { extern G* g_0083e518_0; void fn_00bc8ec0(void*, R*); void fn_00bc8ed0(void*, u8); }
extern "C" {
extern "C" int fn_0083e518(S* s) { R* r = s->r; if (!r || !r->q || !Bx(r->q->f)) return 0; void* m = g_0083e518_0->h->m; fn_00bc8ec0(m, r); fn_00bc8ed0(m, s->k); s->k = 0; s->f = 0; return 1; }
}
