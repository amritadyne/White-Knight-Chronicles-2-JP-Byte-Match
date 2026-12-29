#include "wkc2.h"
struct H; struct K; struct X; struct W0 { char p[508]; X* k508; }; struct GG0 { W0* k0; }; extern GG0* g_014fae3c; struct K16 { char p[4]; u16 h4, h6; }; struct S { char p[16]; K16* k16; }; struct TT { void* a; void* b; void* c; u16 n, h2, h4; };
extern "C" K* fn_0037a39c(H*, int);
extern "C" void* fn_00031c3c(K*, u32, int, int);
extern "C" void fn_00bc2f30(void*, int, u32);
extern "C" u8 fn_0037a360(H*);
extern "C" void fn_00bc2ee0(void*, const void*, u32);
extern "C" void fn_003340b0(X*, int);
extern "C" void fn_00334fbc(X*, int, TT*, int);

static inline void* zal(K* k, u32 z) { void* p = fn_00031c3c(k, z, 16, 0); if (p) fn_00bc2f30(p, 0, z); return p; } static inline void* dup(K* k, const void* d, u32 n) { void* p = fn_00031c3c(k, n, 16, 0); fn_00bc2ee0(p, d, n); return p; }
extern "C" bool fn_00481dfc(S* s, H* h, const void* d, u32 n) { if (!h || !d || !n) return false; if (!fn_0037a360(h)) return false; K* k = fn_0037a39c(h, 0); if (!k) return false; X* x = g_014fae3c->k0->k508; if (x) { TT t; fn_003340b0(x, 0); t.a = dup(k, d, n); t.n = n; t.h2 = s->k16->h6; u32 z = t.h2 * 8; void* q = fn_00031c3c(k, z, 16, 0); t.b = q; if (q) fn_00bc2f30(q, 0, z); t.h4 = s->k16->h4; u32 z2 = t.h4 * 12; void* q2 = fn_00031c3c(k, z2, 16, 0); t.c = q2; if (q2) fn_00bc2f30(q2, 0, z2); fn_00334fbc(x, 0, &t, 1); } return true; }
