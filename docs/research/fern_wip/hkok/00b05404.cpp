extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
extern "C" { u32 fn_00b32610(void*); void fn_00b3990c(void*); }
struct Nd { u32 k, len, x, y; inline Nd() { y = 0; x = 0; len = 0; k = 1; } }; inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
struct Bf { u32 h; char* base; int z;  u32 cur; u32 cap;  u32 last; bool set; inline bool fit(u32 n) const { return n + (cur + 256) < cap; } inline void nw() { set = false; cur = last + 16; } 
inline void* get(u32 n) { last = cur; set = true; cur += n; return base + last; } };
extern "C" { Bf* fn_00b3d44c(void*, u32); void* fn_00b3258c(Bf*, u32); }
extern void* g __asm__("lbl_G");
struct Pk { u16 t, n; union { struct { u32 v; int e; int d; } i; struct { short c, d; int e; int g; } s; } u; }; struct Dd { u32 a, b, c, d; }; struct Df { float a, b, c, d; }; struct Dx { float a; u32 b; };
struct C { Bf* b; u32 h; Nd* n; inline void grow() { Nd* o = n; o->len = fn_00b32610(b) - (u32)n - 16; fn_00b3990c(g); b = fn_00b3d44c(g, 0); h = b->h; n = new (fn_00b3258c(b, 16)) Nd; b->nw(); } };
union V { struct { u32 x, y, z, w; } u; float f[4]; };
void f(C* c, float x, float y, float w, float h) { if (!c->b->fit(32)) c->grow(); Bf* q = c->b; q->last = q->cur; char* z = q->base; z += q->last; Pk* p = (Pk*)z; p->t = 32; p->n = 16; p->u.i.v = 0; V* d = (V*)(p + 1); d->f[0] = x; d->f[1] = y; d->f[2] = w; d->f[3] = h; q->set = false; q->cur = q->last + 32; }
// as ._Z1fP1Cffff 00b05404
