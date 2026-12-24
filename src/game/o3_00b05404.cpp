extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
extern "C" { u32 fn_00b32610(void*); void fn_00b3990c(void*); }
struct Nd_00b05404 { u32 k, len, x, y; inline Nd_00b05404() { y = 0; x = 0; len = 0; k = 1; } }; inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
struct Bf_00b05404 { u32 h; char* base; int z;  u32 cur; u32 cap;  u32 last; bool set; inline bool fit(u32 n) const { return n + (cur + 256) < cap; } inline void nw() { set = false; cur = last + 16; } 
inline void* get(u32 n) { last = cur; set = true; cur += n; return base + last; } };
extern "C" { Bf_00b05404* fn_00b3d44c(void*, u32); void* fn_00b3258c(Bf_00b05404*, u32); }
extern void* g __asm__("lbl_G");
struct Pk_00b05404 { u16 t, n; union { struct { u32 v; int e; int d; } i; struct { short c, d; int e; int g; } s; } u; }; struct Dd_00b05404 { u32 a, b, c, d; }; struct Df_00b05404 { float a, b, c, d; }; struct Dx_00b05404 { float a; u32 b; };
struct C_00b05404 { Bf_00b05404* b; u32 h; Nd_00b05404* n; inline void grow() { Nd_00b05404* o = n; o->len = fn_00b32610(b) - (u32)n - 16; fn_00b3990c(g); b = fn_00b3d44c(g, 0); h = b->h; n = new (fn_00b3258c(b, 16)) Nd_00b05404; b->nw(); } };
union V_00b05404 { struct { u32 x, y, z, w; } u; float f[4]; };
void f_00b05404(C_00b05404* c, float x, float y, float w, float h) { if (!c->b->fit(32)) c->grow(); Bf_00b05404* q = c->b; q->last = q->cur; char* z = q->base; z += q->last; Pk_00b05404* p = (Pk_00b05404*)z; p->t = 32; p->n = 16; p->u.i.v = 0; V_00b05404* d = (V_00b05404*)(p + 1); d->f[0] = x; d->f[1] = y; d->f[2] = w; d->f[3] = h; q->set = false; q->cur = q->last + 32; }
// as ._Z10f_00b05404P10C_00b05404ffff 00b05404
