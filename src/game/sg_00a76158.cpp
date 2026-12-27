#include "wkc2.h"
struct Ds_00a76158 { u32 m_0, m_4; }; struct Bs_00a76158 { void* p; u32 n; }; typedef void (*Cb)(u32, void*); typedef void (*Cd)(u32, u32, Bs_00a76158*, void*);
extern "C" { int fn_00a76d30(Ds_00a76158*, u32*); int fn_00a76db4(Ds_00a76158*, int, u32*, u32*, Bs_00a76158*, u32*); }
int f_00a76158(Ds_00a76158* p, Cb a, Cd b, Cb c, void* u) { Bs_00a76158 s; u32 z, h, x, y; if (p == 0 || a == 0 || b == 0 || c == 0) return -1; z = 0; s.p = __builtin_alloca(p->m_4); int r = fn_00a76d30(p, &h); if (r == -1) return r; a(h, u); do { s.n = p->m_4; r = fn_00a76db4(p, r, &x, &y, &s, &z); if (r == -1) return r; b(y, x, &s, u); } while (z == 0); c(h, u); return r; }
// as ._Z10f_00a76158P11Ds_00a76158PFvjPvEPFvjjP11Bs_00a76158S1_ES3_S1_ 00a76158
