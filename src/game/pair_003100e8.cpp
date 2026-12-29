#include "wkc2.h"
struct Nd { u32 k0; u16 h4; Nd* nx; }; struct L { Nd* hd; Nd* tl; u16 h8, n; };
extern "C" static void __attribute__((noinline)) stub_0030fde0(Nd* p0, Nd* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" Nd* fn_003100e8(u32 key, L* l) { Nd* pv = 0; Nd* p = l->hd; u16 n = l->n; for (u32 i = 0; i < n; i++) { if (p->k0 == key) { Nd* e = p; Nd* la = 0; int c = 0; while (e && e->k0 == key) { la = e; c++; e->k0 = 0; e->h4 = 0; Nd* x = e->nx; e = x; } l->n = n - c; if (pv) { stub_0030fde0(pv, la->nx); if (l->tl == la) l->tl = pv; } else { l->hd = la->nx; if (!l->hd) { l->tl = 0; l->n = 0; } } stub_0030fde0(la, 0); return p; } pv = p; p = p->nx; } return 0; }
