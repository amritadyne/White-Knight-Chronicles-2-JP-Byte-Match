#include "wkc2.h"
typedef u32 __attribute__((may_alias)) ua; // read and written through a union in_00b8a050 the original
#include "wkc2.h"
struct St_00b8a050 { int n; int b; }; extern St_00b8a050 st __asm__("lbl_S");
extern "C" { u32* fn_00b79444(void*, u8); void fn_00bcdc40(void*); }
extern void* gc __asm__("lbl_G");
struct Nd_00b8a050 { u32 z0[2]; u32 sz; u32 z1[2]; u32 t; u32 z2; const char* x28; Nd_00b8a050* p32; Nd_00b8a050* n36; u32 z3[2]; Nd_00b8a050* nx; };
inline void nd_del(Nd_00b8a050* n) { fn_00bcdc40(n); st.n--; st.b -= 52; }
struct Bk_00b8a050 { int n[32]; };
static inline void lk1(Nd_00b8a050* q, Nd_00b8a050* p, ua x) { q->x28 = (const char*)x; q->p32 = p; if (p) p->n36 = q; }
static inline void lk2(Nd_00b8a050* p, Nd_00b8a050* q, int x) { q->x28 = (const char*)x; q->p32 = p; if (p) p->n36 = q; }
struct Pl_00b8a050 { u32 z0[2]; Nd_00b8a050* h; Nd_00b8a050* w12; u32 z1; u8 z2[3]; bool u23; int c; int s; int i; int a36[32]; int a164[32]; inline void ul(Nd_00b8a050* n) { int k = i; c--; int x = (int)n->x28; Nd_00b8a050* q = n->n36; Nd_00b8a050* p = n->p32; s -= n->sz; a36[k]--; a164[k] -= n->sz; q->p32 = p; q->x28 = (const char*)x; if (p) p->n36 = q; w12 = q;  } inline void rm(Nd_00b8a050* pv, Nd_00b8a050* n, Nd_00b8a050* nx) { if (pv) pv->nx = nx; if (n == h) h = nx; ul(n); nd_del(n);  } };
void f_00b8a050(Pl_00b8a050* p, bool a) { u32 tag = *fn_00b79444(gc, p->u23); Nd_00b8a050* n = p->h; Nd_00b8a050* pv = 0; while (n) { Nd_00b8a050* nx = n->nx; if (a ? n->t <= tag : n->t < tag) p->rm(pv, n, nx); else pv = n; n = nx; } }
// as ._Z10f_00b8a050P11Pl_00b8a050b 00b8a050
