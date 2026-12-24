extern "C" void stub_any();
#include "wkc2.h"

extern "C" void stub_any();
#include <altivec.h>
extern "C" { u32 fn_00b32610(void*); void fn_00b3990c(void*); }
struct Nd_00b034f0 { u32 k, len, x, y; inline Nd_00b034f0() { y = 0; x = 0; len = 0; k = 1; } }; inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
struct Bf_00b034f0 { u32 h; char* base; int z;  u32 cur; u32 cap;  u32 last; bool set; inline bool fit(u32 n) const { return n + (cur + 256) < cap; } inline void nw() { set = false; cur = last + 16; } 
inline void* get(u32 n) { last = cur; set = true; cur += n; return base + last; } };
extern "C" { Bf_00b034f0* fn_00b3d44c(void*, u32); void* fn_00b3258c(Bf_00b034f0*, u32); }
extern void* g __asm__("lbl_G");
struct Pk_00b034f0 { u16 t, n; union { struct { u32 v; int e; int d; } i; struct { short c, d; int e; int g; } s; } u; }; struct Dd_00b034f0 { u32 a, b, c, d; }; struct Df_00b034f0 { float a, b, c, d; }; struct Dx_00b034f0 { float a; u32 b; };
struct C_00b034f0 { Bf_00b034f0* b; u32 h; Nd_00b034f0* n; inline void grow() { Nd_00b034f0* o = n; o->len = fn_00b32610(b) - (u32)n - 16; fn_00b3990c(g); b = fn_00b3d44c(g, 0); h = b->h; n = new (fn_00b3258c(b, 16)) Nd_00b034f0; b->nw(); } };
extern "C" { void* fn_00b32654(Bf_00b034f0*, u32); void* fn_00c62684(void*, u32); void fn_00b00ec4(u32, void*); void fn_00b3d670(void*); }
typedef vector float vf;
struct M3_00b034f0 { vf a, b, c; };
static inline void vc(void* r, const void* m) { vf* d = (vf*)r; const vf* s = (const vf*)m; for (int i = 0; i < 3; i++) *d++ = *s++; }
static inline void vc2(void* r, const void* m) { *(vf*)r = *(const vf*)m; vf* d = (vf*)r + 1; const vf* s = (const vf*)m + 1; *d = *s; d[1] = s[1]; }
struct M4_00b034f0 { vf a, b, c, d; };
static inline void tr(M4_00b034f0* r, const M4_00b034f0* m) { vf t2 = vec_mergeh(m->a, m->c); vf t0 = vec_mergel(m->a, m->c); vf t3 = vec_mergeh(m->b, m->d); vf t1 = vec_mergel(m->b, m->d); r->a = vec_mergeh(t2, t3); r->b = vec_mergel(t2, t3); r->c = vec_mergeh(t0, t1); r->d = vec_mergel(t0, t1); }
void f_00b034f0(C_00b034f0* c, const M4_00b034f0* m) { M4_00b034f0 k; tr(&k, m); Pk_00b034f0* p = (Pk_00b034f0*)fn_00c62684(c, 16); M3_00b034f0* r = (M3_00b034f0*)fn_00b32654(c->b, 48); vc(r, &k); p->n = 0; p->u.s.d = 48; p->u.s.e = 0; p->u.s.c = 0; p->u.s.g = (u32)r; p->t = 22; Bf_00b034f0* q = c->b; q->set = false; q->cur = q->last + 16; }
// as ._Z10f_00b034f0P10C_00b034f0PK11M4_00b034f0 00b034f0
