#include "wkc2.h"
struct Ds { u32 m_0, m_4; }; struct Bs { void* p; u32 n; }; typedef void (*Cb)(u32, void*); typedef void (*Cd)(u32, u32, Bs*, void*);
extern "C" { int fn_00a76d30(Ds*, u32*); int fn_00a76db4(Ds*, int, u32*, u32*, Bs*, u32*); }
int f(Ds* p, Cb a, Cd b, Cb c, void* u) { u32 h, x, y, z; Bs s; if (p == 0 || a == 0 || b == 0 || c == 0) return -1; z = 0; s.p = __builtin_alloca(p->m_4); int r = fn_00a76d30(p, &h); if (r == -1) return r; a(h, u); do { s.n = p->m_4; r = fn_00a76db4(p, r, &x, &y, &s, &z); if (r == -1) return r; b(y, x, &s, u); } while (z == 0); c(h, u); return r; }
// as ._Z1fP2DsPFvjPvEPFvjjP2BsS1_ES3_S1_ 00a76158
