#include "wkc2.h"
struct AG { u32 a, b; }; struct TT; extern TT g_011aff30;
extern "C" { int fn_00041b4c(AG*); float fn_00041b94(AG*); const char* fn_00041bd0(AG*); u32 fn_000769b4(TT*, const char*, int, int, int, int); }
static inline u32 hs(const char* s) { return fn_000769b4(&g_011aff30, s, 0, -1, 0, 0); }
struct GG { void* k0; void* k4; u32 z[3]; void* k20; }; struct TG { GG* g; }; extern TG g_014fae3c;
struct S { char p[122468]; u32 a[8]; u8 n; };
extern "C" { void* fn_0016820c(void*, u32); bool fn_00167128(void*, void*, int, const char*, void*, void*, int, int); u32 fn_002e9830(void*); }
extern "C" int fn_00218dac(S* s, const char* nm, void* x, void* y, u32 h) { if (!nm) return 0; if (s->n > 7) return 0; u32 k = hs(nm); for (int i = 0; i != s->n; i++) if (s->a[i] == k) return 1; if (!h) h = fn_002e9830(g_014fae3c.g->k0); void* w = g_014fae3c.g->k4; void* o = fn_0016820c(w, h); if (!o) return 0; if (!fn_00167128(w, o, 19, nm, x, y, 0, 0)) return 0; s->a[s->n++] = k; return 1; }
