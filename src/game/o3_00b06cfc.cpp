extern "C" void stub_any();
#include "wkc2.h"
// the function starts at 12 mod 16 in the original file
__asm__(".text\n\tnop\n\tnop\n\tnop\n");
extern "C" void stub_any();
extern "C" { u32 fn_00b32610(void*); void fn_00b3990c(void*); }
struct Nd_00b06cfc { u32 k, len, x, y; inline Nd_00b06cfc() { y = 0; x = 0; len = 0; k = 1; } }; inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
struct Bf_00b06cfc { u32 h; char* base; int z;  u32 cur; u32 cap;  u32 last; bool set; inline bool fit(u32 n) const { return n + (cur + 256) < cap; } inline void nw() { set = false; cur = last + 16; } 
inline void* get(u32 n) { last = cur; set = true; cur += n; return base + last; } };
extern "C" { Bf_00b06cfc* fn_00b3d44c(void*, u32); void* fn_00b3258c(Bf_00b06cfc*, u32); }
extern void* g __asm__("lbl_G");
struct Pk_00b06cfc { u16 t, n; union { struct { u32 v; int e; int d; } i; struct { short c, d; int e; int g; } s; } u; }; struct Dd_00b06cfc { u32 a, b, c, d; }; struct Df_00b06cfc { float a, b, c, d; }; struct Dx_00b06cfc { float a; u32 b; };
struct C_00b06cfc { Bf_00b06cfc* b; u32 h; Nd_00b06cfc* n; inline void grow() { Nd_00b06cfc* o = n; o->len = fn_00b32610(b) - (u32)n - 16; fn_00b3990c(g); b = fn_00b3d44c(g, 0); h = b->h; n = new (fn_00b3258c(b, 16)) Nd_00b06cfc; b->nw(); } };
extern "C" { void* fn_00b32654(Bf_00b06cfc*, u32); void* fn_00c62684(void*, u32); void fn_00b00ec4(u32, void*); void fn_00b3d670(void*); }
typedef vector float vf;
struct It_00b06cfc { u16 a, b; }; struct De_00b06cfc { u32 z[3]; u16 n; };
extern "C" { De_00b06cfc* fn_00b5b350(void*, u32); const It_00b06cfc* fn_00b5b394(void*, De_00b06cfc*); void* fn_00b5b3b0(void*, u32); }
void f_00b06cfc(C_00b06cfc* c, void* o, u32 x) { De_00b06cfc* e = fn_00b5b350(o, x); const It_00b06cfc* t = fn_00b5b394(o, e); u32 z = e->n * 32; if (!c->b->fit(z)) c->grow(); Pk_00b06cfc* p = (Pk_00b06cfc*)c->b->get(z); for (u32 i = 0; i < e->n; i++) { u32 id = t->a; void* v = fn_00b5b3b0(o, t->b); *(vf*)(p + 1) = *(vf*)v; p->n = 16; p->t = 25; p->u.s.d = 0; p->u.i.e = id + 9; p->u.s.c = 0; t++; p += 2; } Bf_00b06cfc* q = c->b; q->set = false; q->cur = q->last + z; }
// as ._Z10f_00b06cfcP10C_00b06cfcPvj 00b06cfc
