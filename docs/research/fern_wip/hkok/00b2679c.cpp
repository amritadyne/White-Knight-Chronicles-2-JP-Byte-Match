extern "C" void stub_any();
#include "wkc2.h"
struct Hn { u32 hi : 16; u32 lo : 16; };
struct Vl { int v[3]; };
struct En { char c0[16]; int k; char c20[16]; Vl v; Vl* as2() { return this && k == 1 ? &v : 0; } Vl* as(int q) { return k == q ? &v : 0; } };
struct Ls { int z; u32 n; En* d; En* at(u32 i) { return i < n ? &d[i] : 0; } };
struct Rg { u16 a, id; Ls l; int pad[6]; };
struct Rt { char h[776]; Rg r[128]; Rg* g2(u32 h) { return h <= 127 ? &r[h] : 0; } Rg* g3(u16 h) { return h <= 127 ? &r[h] : 0; } Rg* g4(u32 h) { if (h > 127) return 0; return r + h; } Rg* g5(int h) { return h >= 0 && h <= 127 ? &r[h] : 0; } Rg* get(u32 h2) { Rg* g = 0; if (h2 <= 127) g = &r[h2]; return g; } };
static inline Vl* cs(En* e) { if (!e) return 0; switch (e->k) { case 1: return &e->v; } return 0; }
static inline bool eq(Rg* g, Hn h) { return g->id == h.lo; }
static inline bool ew(Rg* g, const Hn& h) { return g->id == h.lo; }
static inline bool ex(Rg* g, u16 h) { return g->id == h; }
struct Hd { Rt* t; Vl* f(u32 id, u32 i); };
Vl* Hd::f(u32 id0, u32 i) { Hn id = *(Hn*)&id0; u32 h = id.hi; Rg* g = &t->r[h]; if (h > 127) g = 0; if (g->id != (u16)id.lo) __asm__ volatile ("tw 31,1,1"); Ls* l = &g->l; if (l->n > i) { En* e = &l->d[i]; Vl* v = &e->v; if (e && e->k == 1) return v; return 0; } return 0; }
// as ._ZN2Hd1fEjj 00b2679c
