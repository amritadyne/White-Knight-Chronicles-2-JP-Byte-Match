extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
extern "C" { u32 fn_00b32610(void*); void fn_00b3990c(void*); }
struct Nd_00b0516c { u32 k, len, x, y; inline Nd_00b0516c() { y = 0; x = 0; len = 0; k = 1; } }; inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
struct Bf_00b0516c { u32 h; char* base; int z;  u32 cur; u32 cap;  u32 last; bool set; inline bool fit(u32 n) const { return n + (cur + 256) < cap; } inline void nw() { set = false; cur = last + 16; } 
inline void* get(u32 n) { last = cur; set = true; cur += n; return base + last; } };
extern "C" { Bf_00b0516c* fn_00b3d44c(void*, u32); void* fn_00b3258c(Bf_00b0516c*, u32); }
extern void* g __asm__("lbl_G");
struct Pk_00b0516c { u16 t, n; union { u32 a; int e; short s[2]; }; u32 b, c; u32 d; };
struct C_00b0516c { Bf_00b0516c* b; u32 h; Nd_00b0516c* n; inline void grow() { Nd_00b0516c* o = n; o->len = fn_00b32610(b) - (u32)n - 16; fn_00b3990c(g); b = fn_00b3d44c(g, 0); h = b->h; n = new (fn_00b3258c(b, 16)) Nd_00b0516c; b->nw(); } };
void f_00b0516c(C_00b0516c* c) { if (!c->b->fit(16)) c->grow(); Bf_00b0516c* q = c->b; q->last = q->cur; char* z = q->base; z += q->last; Pk_00b0516c* p = (Pk_00b0516c*)z; p->t = 26; p->n = 0; p->a = 0;  q->set = false; q->cur = q->last + 16; }
// as ._Z10f_00b0516cP10C_00b0516c 00b0516c
