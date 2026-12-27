extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
#include <altivec.h>
extern "C" { u32 fn_00b32610(void*); void fn_00b3990c(void*); }
struct Nd_00b03334 { u32 k, len, x, y; inline Nd_00b03334() { y = 0; x = 0; len = 0; k = 1; } }; inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
struct Bf_00b03334 { u32 h; char* base; int z;  u32 cur; u32 cap;  u32 last; bool set; inline bool fit(u32 n) const { return n + (cur + 256) < cap; } inline void nw() { set = false; cur = last + 16; } 
inline void* get(u32 n) { last = cur; set = true; cur += n; return base + last; } };
extern "C" { Bf_00b03334* fn_00b3d44c(void*, u32); void* fn_00b3258c(Bf_00b03334*, u32); }
extern void* g __asm__("lbl_G");
struct Pk_00b03334 { u16 t, n; union { struct { u32 v; int e; int d; } i; struct { short c, d; int e; int g; } s; } u; }; struct Dd_00b03334 { u32 a, b, c, d; }; struct Df_00b03334 { float a, b, c, d; }; struct Dx_00b03334 { float a; u32 b; };
struct C_00b03334 { Bf_00b03334* b; u32 h; Nd_00b03334* n; inline void grow() { Nd_00b03334* o = n; o->len = fn_00b32610(b) - (u32)n - 16; fn_00b3990c(g); b = fn_00b3d44c(g, 0); h = b->h; n = new (fn_00b3258c(b, 16)) Nd_00b03334; b->nw(); } };
extern "C" { void* fn_00b32654(Bf_00b03334*, u32); void* fn_00c62684(void*, u32); void fn_00b00ec4(u32, void*); void fn_00b3d670(void*); }
typedef vector float vf;
struct M4_00b03334 { vf a, b, c, d; }; struct M3_00b03334 { vf a, b, c; };
static inline void tr(M4_00b03334* r, const M4_00b03334* m) { vf t2 = vec_mergeh(m->a, m->c), t0 = vec_mergel(m->a, m->c), t3 = vec_mergeh(m->b, m->d), t1 = vec_mergel(m->b, m->d); r->a = vec_mergeh(t2, t3); r->b = vec_mergel(t2, t3); r->c = vec_mergeh(t0, t1); r->d = vec_mergel(t0, t1); }
void f_00b03334(C_00b03334* c, const M4_00b03334* m) { Pk_00b03334* p = (Pk_00b03334*)fn_00c62684(c, 16); M4_00b03334* r = (M4_00b03334*)fn_00b32654(c->b, 64); tr(r, m); p->t = 37; p->n = 0; p->u.s.c = 0; p->u.s.d = 64; p->u.s.g = (u32)r; Bf_00b03334* q = c->b; q->set = false; q->cur = q->last + 16; }
// as ._Z10f_00b03334P10C_00b03334PK11M4_00b03334 00b03334
