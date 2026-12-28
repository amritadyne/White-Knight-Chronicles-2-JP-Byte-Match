#include "wkc2.h"
struct Q { char p[284]; void* h; }; struct BB { u32 z[2]; Q* q; }; struct GG { char p[108]; BB* r; char q[16]; void* m; }; struct E { char p[118]; u16 k; }; struct S { char p[28]; int k; }; extern "C" { extern GG* g_0013dde0_0; E* fn_003f4904(void*, s64); void* fn_003f7eb8(void*, void*); void fn_000fea38(void*, void*, u16, int, int); }
extern "C" {
extern "C" void fn_0013dde0(S* s) { BB* r = g_0013dde0_0->r; void* m = g_0013dde0_0->m; if (!r) return; Q* q = r->q; if (!q) return; void* h = q->h; if (__builtin_expect((!h) != 0, 0)) return; E* e = fn_003f4904(h, s->k); if (!e) return; char* n = (char*)e + 3; if (fn_003f7eb8(h, n)) return; fn_000fea38(m, n, e->k, 0, 0); }
}
