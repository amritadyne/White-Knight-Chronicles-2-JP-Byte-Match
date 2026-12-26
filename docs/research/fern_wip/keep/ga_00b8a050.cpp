#include "wkc2.h"
#include "wkc2.h"
struct St { int n; int b; }; extern St st __asm__("lbl_S");
extern "C" { u32* fn_00b79444(void*, u8); void fn_00bcdc40(void*); }
extern void* gc __asm__("lbl_G");
struct Nd { u32 z0[2]; u32 sz; u32 z1[2]; u32 t; u32 z2; u32 x28; Nd* p32; Nd* n36; u32 z3[2]; Nd* nx; };
inline void nd_del(Nd* n) { fn_00bcdc40(n); st.n--; st.b -= 52; }
struct Bk { int n[32]; };
static inline void lk1(Nd* q, Nd* p, u32 x) { q->x28 = x; q->p32 = p; if (p) p->n36 = q; }
static inline void lk2(Nd* p, Nd* q, u32 x) { q->x28 = x; q->p32 = p; if (p) p->n36 = q; }
struct Pl { u32 z0[2]; Nd* h; Nd* w12; u32 z1; u8 z2[3]; u8 u23; int c; int s; int i; int a36[32]; int a164[32]; inline void ul(Nd* n) { int k = i; c--; int x = n->x28; Nd* q = n->n36; Nd* p = n->p32; s -= n->sz; a36[k]--; a164[k] -= n->sz; q->p32 = p; q->x28 = x; if (p) p->n36 = q; w12 = q;  } inline void rm(Nd* pv, Nd* n, Nd* nx) { if (pv) pv->nx = nx; if (h == n) h = nx; ul(n); nd_del(n);  } };
void f(Pl* p, bool a) { u32 tag = *fn_00b79444(gc, p->u23); Nd* n = p->h; Nd* pv = 0; while (n) { Nd* nx = n->nx; if (a ? n->t <= tag : n->t < tag) p->rm(pv, n, nx); else pv = n; n = nx; } }
// as ._Z1fP2Plb 00b8a050
