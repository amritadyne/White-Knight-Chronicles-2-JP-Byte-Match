#include "wkc2.h"
struct X { u32 a, b; u8 k8; }; struct E { X* k0; u32 k4; u16 k8; }; struct H { u16 n; char p[10]; E** a; E* fst() const { return n ? &(*a)[n - 1] : 0; } }; struct C { u32 k0; H h;  E* fst() { return h.fst(); } E* at(u32 i) { return i ? &(*h.a)[i - 1] : 0; } }; static inline E* fst(H* h) { return h->n ? &(*h->a)[h->n - 1] : 0; } struct G { char p[524]; C k524; }; extern G* g_014fd470; struct HH { char p[20]; struct N* k20; }; extern HH* g_014fae3c; extern char g_0135d008, g_0135cd90;
extern "C" struct Y* fn_00bc3e60(X*, void*, void*, int);
extern "C" struct Z* fn_0051387c(struct Y*);
extern "C" void fn_00157368(struct Z*, int);
extern "C" void fn_0015730c(struct Z*, int, int);
extern "C" void fn_00bc7830(N*, struct Z*);
extern "C" void fn_004e0700(void* s, bool a, bool b) { if (!g_014fd470) return; if (!a && !b) return; C* c = &g_014fd470->k524; N* n = g_014fae3c->k20; for (E* e = fst(&c->h); e; e = c->at(e->k8)) { X* x = e->k0; if (x && x->k8) { Z* z = fn_0051387c(fn_00bc3e60(x, &g_0135d008, &g_0135cd90, 0)); if (z) { if (a) { fn_00157368(z, 1); fn_0015730c(z, 1, 30); } if (b) fn_00bc7830(n, z); } } } }
