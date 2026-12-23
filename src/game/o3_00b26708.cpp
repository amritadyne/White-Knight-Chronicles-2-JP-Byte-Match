extern "C" void stub_any();
#include "wkc2.h"
struct Hn_00b26708 { u32 hi : 16; u32 lo : 16; };
struct Vl_00b26708 { int v[3]; };
struct En_00b26708 { char c0[16]; int k; char c20[16]; Vl_00b26708 v; Vl_00b26708* as2() { return this && k == 0 ? &v : 0; } Vl_00b26708* as(int q) { return k == q ? &v : 0; } };
struct Ls_00b26708 { int z; u32 n; En_00b26708* d; En_00b26708* at(u32 i) { return i < n ? &d[i] : 0; } };
struct Rg_00b26708 { u16 a, id; Ls_00b26708 l; int pad[6]; };
struct Rt_00b26708 { char h[776]; Rg_00b26708 r[128]; Rg_00b26708* g2(u32 h) { return h <= 127 ? &r[h] : 0; } Rg_00b26708* g3(u16 h) { return h <= 127 ? &r[h] : 0; } Rg_00b26708* g4(u32 h) { if (h > 127) return 0; return r + h; } Rg_00b26708* g5(int h) { return h >= 0 && h <= 127 ? &r[h] : 0; } Rg_00b26708* get(u32 h2) { Rg_00b26708* g = 0; if (h2 <= 127) g = &r[h2]; return g; } };
static inline Vl_00b26708* cs(En_00b26708* e) { if (!e) return 0; switch (e->k) { case 0: return &e->v; } return 0; }
static inline bool eq(Rg_00b26708* g, Hn_00b26708 h) { return g->id == h.lo; }
static inline bool ew(Rg_00b26708* g, const Hn_00b26708& h) { return g->id == h.lo; }
static inline bool ex(Rg_00b26708* g, u16 h) { return g->id == h; }
struct Hd_00b26708 { Rt_00b26708* t; Vl_00b26708* f(u32 id, u32 i); };
Vl_00b26708* Hd_00b26708::f(u32 id0, u32 i) { Hn_00b26708 id = *(Hn_00b26708*)&id0; u32 h = id.hi; Rg_00b26708* g = &t->r[h]; if (h > 127) g = 0; if (g->id != (u16)id.lo) __asm__ volatile ("tw 31,1,1"); Ls_00b26708* l = &g->l; if (l->n > i) { En_00b26708* e = &l->d[i]; Vl_00b26708* v = &e->v; if (e && e->k == 0) return v; return 0; } return 0; }
// as ._ZN11Hd_00b267081fEjj 00b26708
